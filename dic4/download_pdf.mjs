import fs from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import { pathToFileURL } from "node:url";

const mcpHttpUrl = pathToFileURL(
  path.join(
    os.homedir(),
    "tools",
    "node",
    "node_modules",
    "@netique",
    "overleaf-mcp",
    "dist",
    "api",
    "http.js"
  )
).href;

const { olPostJson, olGet, asJson, expectOk } = await import(mcpHttpUrl);

const [projectId, outPdfPath, rootDoc = "main.tex"] = process.argv.slice(2);
if (!projectId || !outPdfPath) {
  console.error("Usage: node download_pdf.mjs <project_id> <out_pdf_path> [root_doc]");
  process.exit(1);
}

const compileRes = await olPostJson(`project/${projectId}/compile?auto_compile=true`, {
  check: "silent",
  draft: false,
  incrementalCompilesEnabled: true,
  rootResourcePath: rootDoc,
  stopOnFirstError: false,
});
const result = await asJson(compileRes, `POST project/${projectId}/compile`);

const pdfEntry = (result.outputFiles ?? []).find((f) => f.path === "output.pdf");
if (!pdfEntry) {
  console.error("Compile result did not produce output.pdf:", JSON.stringify(result, null, 2));
  process.exit(2);
}

const params = new URLSearchParams();
if (result.clsiServerId) params.set("clsiserverid", result.clsiServerId);
if (result.compileGroup) params.set("compileGroup", result.compileGroup);
const base = pdfEntry.url.replace(/^\/+/, "");
const sep = base.includes("?") ? "&" : "?";
const dlPath = params.toString() ? `${base}${sep}${params.toString()}` : base;

const pdfRes = await olGet(dlPath);
await expectOk(pdfRes, `GET ${dlPath}`);
const buf = Buffer.from(await pdfRes.arrayBuffer());

await fs.mkdir(path.dirname(outPdfPath), { recursive: true });
await fs.writeFile(outPdfPath, buf);
console.log(
  JSON.stringify(
    {
      ok: true,
      project_id: projectId,
      status: result.status,
      out_pdf: outPdfPath,
      bytes: buf.length,
    },
    null,
    2
  )
);
