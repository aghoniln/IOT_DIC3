"""
End-to-End Overleaf MCP Sync, Review-Comment Annotation, Compilation & Dual-PDF Export Pipeline.
Uses `@netique/overleaf-mcp` over official MCP stdio JSON-RPC (`OverleafMCPClient`) to:
  1. Create or open `DIC4_DietSense_IEEE_Before` and `DIC4_DietSense_IEEE_After` on Overleaf
  2. Sync `before/main.tex` -> attach Reviewer Agent comments -> compile -> export `DietSense_IEEE_Draft_Before.pdf`
  3. Sync `after/main.tex` + `after/references.bib` -> compile cleanly -> export `DietSense_IEEE_Draft_After.pdf`
"""
import json
import os
import subprocess
import sys
from pathlib import Path

from overleaf_mcp_client import OverleafMCPClient

ROOT = Path(__file__).resolve().parent
BEFORE_TEX = ROOT / "overleaf" / "before" / "main.tex"
AFTER_TEX = ROOT / "overleaf" / "after" / "main.tex"
AFTER_BIB = ROOT / "overleaf" / "after" / "references.bib"
PDF_DIR = ROOT / "pdf"
NODE_BIN = os.path.expanduser(r"~\tools\node\node.exe")
DOWNLOAD_MJS = ROOT / "download_pdf.mjs"

REVIEW_COMMENTS = [
    (
        "over 1 billion people worldwide live with obesity",
        "[ERR-01 FACT | Critical] Unverified midterm statistic. Replace with WHO 2024 Fact Sheet (2.6B overweight, 940M obese) and Taiwan NAHSIT 2017-2020 (50.3% overweight/obese).",
    ),
    (
        "LLM reasoning to automatically calculate calories",
        "[ERR-03 HONESTY | Critical] Violates core DietSense boundary ('LLM orchestrates, deterministic tools compute'). Standalone LLMs hallucinate nutrient math (~35.8% MAPE).",
    ),
    (
        "demonstrates that DietSense achieves >85\\%",
        "[ERR-03 HONESTY | Critical] Proposal-stage integrity violation: unexecuted experiments MUST be stated strictly as Expected Outcomes, never as completed empirical results.",
    ),
    (
        "Van Horn et al.",
        "[ERR-02 FACT | Critical] Undefined citation key \\cite{vanhorn2024} (renders as [?] in PDF). Replace with verified systematic reviews (Teixeira et al., 2025; Burke et al., SMARTER 2025).",
    ),
    (
        "The innovations of DietSense are:",
        "[ERR-05 STRUCT | Major] Innovation and Contributions overlap heavily, RQ1-RQ3 research questions are missing, and Paper Organization roadmap is omitted.",
    ),
    (
        "Article Summary Table of Existing Studies",
        "[ERR-02 & ERR-07 LATEX/FACT | Major] Single-column table with 8 columns overflows the IEEE two-column margin, and rows [1]-[5] lack verifiable authors/venues. Use \\begin{table*}[t] with verified citations.",
    ),
]


def extract_json_or_text(res: dict):
    if "structuredContent" in res and res["structuredContent"]:
        return res["structuredContent"]
    texts = [c.get("text", "") for c in res.get("content", []) if c.get("type") == "text"]
    combined = "\n".join(texts).strip()
    try:
        return json.loads(combined)
    except Exception:
        return {"raw_text": combined, "isError": res.get("isError", False)}


def ensure_project(client: OverleafMCPClient, title: str) -> str:
    raw = client.call_tool("list_projects", {"name_contains": title})
    listed = extract_json_or_text(raw)
    projects = []
    if isinstance(listed, dict):
        projects = listed.get("projects") or listed.get("items") or []
    for p in projects:
        if p.get("name") == title:
            print(f"[reuse] Found existing Overleaf project '{title}' -> {p['id']}")
            return p["id"]
    # Fallback: parse project id from plain text output if structuredContent was absent
    raw_txt = "\n".join(c.get("text", "") for c in raw.get("content", []) if c.get("type") == "text")
    for line in raw_txt.splitlines():
        if title in line:
            import re
            m = re.search(r"\b([0-9a-f]{24})\b", line)
            if m:
                pid = m.group(1)
                print(f"[reuse-text] Found existing Overleaf project '{title}' -> {pid}")
                return pid
    created = extract_json_or_text(client.call_tool("create_project", {"name": title, "template": "example"}))
    pid = created.get("project_id") or created.get("id")
    if not pid:
        raise RuntimeError(f"Failed to create project {title}: {created}")
    print(f"[create] Created Overleaf project '{title}' -> {pid}")
    return pid


def upsert_doc(client: OverleafMCPClient, project_id: str, doc_path: str, content: str):
    res = client.call_tool(
        "create_doc",
        {"project_id": project_id, "path": doc_path, "content": content, "create_parents": True},
    )
    if res.get("isError"):
        err_text = json.dumps(res, ensure_ascii=False)
        if "already exists" in err_text:
            res = client.call_tool(
                "edit_file",
                {"project_id": project_id, "path": doc_path, "new_content": content, "track": "off"},
            )
    if res.get("isError"):
        raise RuntimeError(f"Failed upserting {doc_path} in {project_id}: {res}")
    client.call_tool("delete_entity", {"project_id": project_id, "path": "universe.jpg"})


def download_pdf(project_id: str, out_path: Path):
    proc = subprocess.run(
        [NODE_BIN, str(DOWNLOAD_MJS), project_id, str(out_path), "main.tex"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    print(proc.stdout.strip())


def main():
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    client = OverleafMCPClient()
    summary = {}
    try:
        # 1. BEFORE Project
        before_id = ensure_project(client, "DIC4_DietSense_IEEE_Before")
        client.call_tool("open_project", {"project_id": before_id})
        upsert_doc(client, before_id, "main.tex", BEFORE_TEX.read_text(encoding="utf-8"))

        existing_comments = extract_json_or_text(
            client.call_tool("list_comments", {"project_id": before_id, "include_resolved": True})
        )
        threads = existing_comments.get("threads", []) if isinstance(existing_comments, dict) else []
        if not threads:
            for quote, note in REVIEW_COMMENTS:
                c_res = client.call_tool(
                    "add_comment",
                    {"project_id": before_id, "path": "main.tex", "quoted_text": quote, "content": note},
                )
                print(f"[comment] Anchored review note on '{quote[:32]}...': isError={c_res.get('isError', False)}")

        before_compile = extract_json_or_text(
            client.call_tool("compile", {"project_id": before_id, "root_doc": "main.tex"})
        )
        print("[compile BEFORE]", json.dumps(before_compile, ensure_ascii=False))
        before_pdf = PDF_DIR / "DietSense_IEEE_Draft_Before.pdf"
        download_pdf(before_id, before_pdf)

        # 2. AFTER Project
        after_id = ensure_project(client, "DIC4_DietSense_IEEE_After")
        client.call_tool("open_project", {"project_id": after_id})
        upsert_doc(client, after_id, "references.bib", AFTER_BIB.read_text(encoding="utf-8"))
        upsert_doc(client, after_id, "main.tex", AFTER_TEX.read_text(encoding="utf-8"))

        after_compile = extract_json_or_text(
            client.call_tool("compile", {"project_id": after_id, "root_doc": "main.tex"})
        )
        print("[compile AFTER]", json.dumps(after_compile, ensure_ascii=False))
        after_pdf = PDF_DIR / "DietSense_IEEE_Draft_After.pdf"
        download_pdf(after_id, after_pdf)

        summary = {
            "before_project_id": before_id,
            "before_url": f"https://www.overleaf.com/project/{before_id}",
            "before_compile": before_compile,
            "before_pdf": str(before_pdf),
            "after_project_id": after_id,
            "after_url": f"https://www.overleaf.com/project/{after_id}",
            "after_compile": after_compile,
            "after_pdf": str(after_pdf),
        }
        (ROOT / "overleaf_build_manifest.json").write_text(
            json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        print("=== PIPELINE COMPLETE ===")
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    finally:
        client.close()


if __name__ == "__main__":
    main()
