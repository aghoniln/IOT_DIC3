---
description: Enforce IEEEtran two-column formatting, A-F rhetorical structure, verifiable citations, and non-fabricated expected outcomes when editing DIC4 LaTeX manuscripts.
---

# DIC4 IEEE Conference Paper Rules

When creating or modifying files under `dic4/`:

1. **Core Separation**: Maintain DietSense's core principle (*"LLM orchestrates, deterministic domain tools compute, rules decide safety"*) across Abstract, Introduction, and Related Work.
2. **No Fabricated Experimental Results**: All performance metrics (`>85%` within `±20%`, `~60%` logging time reduction, `SUS > 70`, `100%` provenance & safety interception) MUST be stated as *expected outcomes* or *evaluation targets*, never as completed experimental results.
3. **Verified Citations Only**: Every factual claim in `dic4/overleaf/after/` MUST map to a verified entry in `dic4/overleaf/after/references.bib`.
4. **IEEEtran Hygiene**: Use `\documentclass[conference]{IEEEtran}`, `\begin{table*}[t]` for wide literature comparison tables, `` ``...'' `` for quotation marks, `--` for number ranges, and `$\pm$` for tolerances.
5. **No Leaked Credentials**: Never commit Overleaf session cookies (`overleaf_session2`) or tokens into Git; keep MCP configs token-free via `@netique/overleaf-mcp` local profile login.
