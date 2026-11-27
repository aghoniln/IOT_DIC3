## ADDED Requirements

### Requirement: Six-part A-to-F IEEE conference abstract
The conference paper draft SHALL begin with a single-paragraph `\begin{abstract}...\end{abstract}` block (150–250 words) and `\begin{IEEEkeywords}...\end{IEEEkeywords}`, progressing strictly through the six A–F moves: **Attention**, **But**, **Cure**, **Development** (eight-module tool-grounded pipeline), **Experiments**, and **Findings**.

#### Scenario: Complete A-to-F progression in abstract
- **WHEN** the Reviewer Agent audits the revised `after/main.tex` abstract
- **THEN** every A–F move SHALL be identifiable in order without exceeding 250 words, and `IEEEkeywords` SHALL include at least five domain-relevant index terms

#### Scenario: Missing rhetorical move in before-draft
- **WHEN** the before-revision draft omits quantitative LLM error evidence in **But** or omits safety interception metrics in **Findings**
- **THEN** the Reviewer Agent SHALL flag the structural gap in `dic4/audit-report.md`

### Requirement: Non-fabricated expected outcomes in abstract
Because the project is at the proposal/draft stage, all quantitative target metrics in the **Findings** move (`>85%` of estimates within `±20%`, `~60%` logging time reduction, `SUS > 70`, `100%` source disclosure and unsafe-input interception) SHALL be framed explicitly as *expected outcomes* or *design targets*, NEVER as completed experimental findings.

#### Scenario: Past-tense result claim detected
- **WHEN** a draft sentence states "experiments show DietSense achieved 87% accuracy" without executed experiments
- **THEN** the Reviewer Agent SHALL classify it as a critical proposal-integrity violation and rewrite it using prospective expected-outcome phrasing
