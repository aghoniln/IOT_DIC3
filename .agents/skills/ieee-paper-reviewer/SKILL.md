---
name: ieee-paper-reviewer
description: >-
  Audits and refactors IEEE Conference LaTeX manuscripts (IEEEtran) using OpenSpec
  requirements and Overleaf MCP. Checks Abstract A-F, Introduction A-F + RQ1-RQ3,
  Related Work (1/2 AI + 1/2 Domain + Article Summary Table + Research Gap),
  citation/statistical verifiability, proposal expected-outcome honesty, and
  two-column LaTeX typography.
---

# IEEE Conference Paper Reviewer & Overleaf MCP Agent

Use this skill whenever reviewing, debugging, refactoring, or compiling an IEEE conference manuscript (specifically **DietSense** in `dic4/overleaf/` or on Overleaf via `@netique/overleaf-mcp`).

---

## 1. Core Review Protocol (Four Mandatory Gates)

Every manuscript audit MUST evaluate the `.tex` and `.bib` files across all four gates defined in `openspec/changes/draft-ieee-conference-paper/specs/`:

### Gate 1 — Factual & Citation Integrity (`[FACT]`)
- **Zero Unverified Numbers**: Flag any statistic lacking an authoritative primary citation (e.g., midterm hallucinations such as *"WHO 2025 over 1 billion obese"*, *"Lancet 2025 43%"*, *"85% of users quit within 30 days"*, *"MyFitnessPal 30% error rate"*, *"NT$50B / NT$300B cost"* without traceable primary reports).
- **Real Peer-Reviewed BibTeX**: Every `\cite{key}` MUST resolve to a real, verifiable publication, clinical guideline, or official database in `references.bib` (with valid venue, year, volume/pages, or URL/DOI). Placeholder citations (`[1]–[5]` without authors/titles) are **CRITICAL** defects.

### Gate 2 — A–F Structural Completeness (`[STRUCT]`)
- **Abstract (Single Paragraph, 150–250 words + `IEEEkeywords`)**:
  - **A (Attention)**: Verified global & Taiwan overweight/obesity prevalence.
  - **B (But)**: High manual logging burden / nonlinear adherence decline + 18%–54% self-report under-reporting + ~35.8% standalone VLM/LLM calorie MAPE.
  - **C (Cure)**: DietSense — conversational, data-grounded, safety-aware Domain AI Agent.
  - **D (Development)**: 8-module architecture (①–⑧) enforcing *"LLM orchestrates, deterministic tools compute, rules decide safety"*.
  - **E (Experiments)**: 500-record Taiwanese dish dataset, MyFitnessPal & pure-LLM baselines, 20-participant × 7-day study plan.
  - **F (Findings)**: Explicit **Expected Outcomes** (`>85%` within `±20%`, `~60%` logging time reduction, `SUS > 70`, `100%` provenance & safety interception).
- **Section I. Introduction**:
  - Must progress cleanly through **A. Attention Getter → B. Background → C. Problem → D. Existing Limitations → E. Innovation → F. Contributions**, plus **RQ1–RQ3** (Accuracy, Burden, Safety & Transparency) and **Paper Organization**.
  - **Innovation** (= architectural novelty vs. prior art) MUST NOT merely repeat **Contributions** (= concrete deliverables).
- **Section II. Related Work**:
  - Balanced **~1/2 AI Technology** (Food NER, RAG & Tool-Using Agents, Multimodal VLM limits) + **~1/2 Nutrition Domain Knowledge** (Energy Balance & Mifflin–St Jeor, IOM AMDR & Atwater 4/4/9, Portion Uncertainty intervals, `<1,200 kcal/day` Safety Guardrails).
  - Full-width **`table*` Article Summary Table** comparing 5 real studies across *Ref, Year, Problem, AI Method, Domain Knowledge, Dataset, Key Findings, Limitations*.
  - Explicit convergence: **Existing Research → Limitations → Research Gap → DietSense**.

### Gate 3 — Proposal Integrity & Domain Safety (`[HONESTY]`)
- **No Fabricated Results**: At the proposal/draft stage, any past-tense or present-perfect claim of unexecuted experiments (e.g., *"DietSense achieved 87.4% accuracy"*, *"our user study showed..."*) is a **CRITICAL** academic integrity error. Rewrite strictly as *expected outcomes* or *evaluation targets*.
- **Deterministic Boundary**: Verify the text never claims the LLM computes calories or decides clinical safety thresholds directly.

### Gate 4 — `IEEEtran` LaTeX Typography & Compilation (`[LATEX]`)
- Document class MUST be `\documentclass[conference]{IEEEtran}`.
- Multi-column comparison tables MUST use `\begin{table*}[t]...\end{table*}` with `tabularx` or `p{...}` column widths so tables never overflow narrow IEEE columns (`Overfull \hbox`).
- Enforce LaTeX directional quotes (`` ``...'' `` instead of straight `"..."`), math mode operators (`$\pm 20\%$`, `$< 1{,}200$`, `--` en-dashes for numeric ranges like `18%--54%`), escaped `\%` / `\&`, and BibTeX `\bibliographystyle{IEEEtran}`.
- Zero undefined citations (`[?]`) and zero LaTeX compilation errors.

---

## 2. Overleaf MCP Execution Workflow (`@netique/overleaf-mcp`)

1. **Verify Session**: Check MCP tools (`ping`, `list_projects`) or run `npx @netique/overleaf-mcp status` (if unauthenticated, run `npx @netique/overleaf-mcp login` to authenticate via Chrome).
2. **Before-Revision Snapshot**:
   - Upload/sync `dic4/overleaf/before/main.tex` (and `references.bib` if applicable) to Overleaf project (or dedicated `Before` project/version).
   - Trigger remote `compile`, inspect build warnings/overfull boxes, and export `dic4/pdf/DietSense_IEEE_Draft_Before.pdf`.
3. **Structured Audit Report**:
   - Generate `dic4/audit-report.md` listing each defect ID (`ERR-01`, `ERR-02`, ...), Gate (`[FACT]`/`[STRUCT]`/`[HONESTY]`/`[LATEX]`), Severity, Before snippet, OpenSpec requirement violated, and After fix.
4. **After-Revision Manuscript**:
   - Upload/sync `dic4/overleaf/after/main.tex` and `dic4/overleaf/after/references.bib` to Overleaf.
   - Trigger remote `compile`, confirm `built_cleanly: true` (zero LaTeX errors, zero `[?]`), and export `dic4/pdf/DietSense_IEEE_Draft_After.pdf`.
