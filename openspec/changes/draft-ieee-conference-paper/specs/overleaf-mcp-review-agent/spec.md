## ADDED Requirements

### Requirement: Four-dimensional academic & LaTeX audit by Reviewer Agent
The project SHALL provide a Reviewer Agent skill (`.agents/skills/ieee-paper-reviewer/SKILL.md`) auditing IEEE conference `.tex` drafts across four mandatory gates: (1) **Factual & Citation Integrity**, (2) **A–F Structural Completeness**, (3) **Proposal Honesty** (non-fabricated expected outcomes), and (4) **IEEEtran Typography** (`table*` sizing, LaTeX punctuation, and zero undefined citations).

#### Scenario: Auditing the before-revision manuscript
- **WHEN** the Reviewer Agent inspects `dic4/overleaf/before/main.tex`
- **THEN** it SHALL produce `dic4/audit-report.md` cataloging every detected error with its category, severity, exact location, violated OpenSpec requirement, and concrete fix applied in `dic4/overleaf/after/main.tex`

### Requirement: Dual-PDF Overleaf MCP compilation and GitHub handover
The workflow SHALL connect to Overleaf via an MCP server compatible with free-tier accounts (`@netique/overleaf-mcp`), synchronize the manuscript sources, compile both the **Before-Revision (flawed)** and **After-Revision (corrected)** LaTeX versions into PDFs (`DietSense_IEEE_Draft_Before.pdf` and `DietSense_IEEE_Draft_After.pdf`), and commit the OpenSpec artifacts (`goal.md`, `proposal.md`, `design.md`, `tasks.md`, `specs/`), LaTeX sources, audit report, and both PDFs to the GitHub repository.

#### Scenario: Dual PDF verification
- **WHEN** the compilation workflow completes
- **THEN** both `dic4/pdf/DietSense_IEEE_Draft_Before.pdf` and `dic4/pdf/DietSense_IEEE_Draft_After.pdf` SHALL exist, be non-empty valid PDF documents, and `after` SHALL compile with zero LaTeX errors and zero `[?]` unresolved references
