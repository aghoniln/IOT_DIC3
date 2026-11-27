## ADDED Requirements

### Requirement: Verifiable A-to-F introduction with research questions
Section I (`\section{Introduction}`) SHALL follow the six-part A–F structure—**Attention Getter**, **Background**, **Problem**, **Existing Limitations**, **Innovation**, and **Contributions**—followed by explicit **Research Questions (RQ1–RQ3)** and a **Paper Organization** paragraph. Every epidemiological or benchmark statistic SHALL cite a verifiable primary source in `references.bib`.

#### Scenario: Unverified midterm statistics in before-draft
- **WHEN** `before/main.tex` cites unverifiable figures such as "WHO 2025 over 1 billion obese", "Lancet 2025 43%", "MyFitnessPal ~30% error rate", or "85% abandon within 30 days" without traceable primary sources
- **THEN** the Reviewer Agent SHALL flag each unverified statistic and replace it in `after/main.tex` with verified citations (WHO 2.6B overweight / 940M obese, Taiwan NAHSIT 50.3%, SMARTER trial nonlinear adherence decline, Poslusna 18%–54% under-reporting, Fridolfsson ~35.8% VLM MAPE)

#### Scenario: Distinct Innovation versus Contributions
- **WHEN** reviewing **Innovation** and **Contributions** in `after/main.tex`
- **THEN** **Innovation** SHALL articulate architectural differentiation ("LLM orchestrates, tools compute", first-class calorie intervals with bounded clarification, deterministic rule-based safety floor) while **Contributions** SHALL enumerate concrete project deliverables (8-module agent, 500-record Taiwanese meal dataset, multi-source nutrition pipeline, evaluation framework)

### Requirement: Traceable research questions mapped to evaluation dimensions
Section I SHALL state three explicit research questions—**RQ1 (Accuracy)**, **RQ2 (Burden)**, and **RQ3 (Safety & Transparency)**—that directly align the system's core design decisions with planned evaluation metrics.

#### Scenario: Missing research questions
- **WHEN** a draft transitions from Innovation directly to Contributions without formal research questions
- **THEN** the Reviewer Agent SHALL report the missing RQ linkage and insert RQ1–RQ3 in the revised manuscript
