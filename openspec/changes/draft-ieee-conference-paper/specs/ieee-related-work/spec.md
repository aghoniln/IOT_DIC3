## ADDED Requirements

### Requirement: Balanced AI technology and nutrition domain review
Section II (`\section{Related Work}`) SHALL devote balanced coverage (~1/2 AI Technology and ~1/2 Nutrition Domain Knowledge): Subsection A SHALL review Food NER, RAG/tool-augmented LLM agents, and multimodal food VLM limits; Subsection B SHALL review energy balance (Mifflin–St Jeor), IOM AMDR/Atwater factors, portion uncertainty intervals, and `<1,200 kcal/day` safety guardrails.

#### Scenario: Balanced dual-domain subsections
- **WHEN** inspecting `after/main.tex` Section II
- **THEN** both AI methodology citations and clinical/nutritional science citations SHALL be substantively integrated rather than listing AI models in isolation

### Requirement: Two-column IEEE Article Summary Table and Research Gap synthesis
Section II SHALL include a full-width two-column table (`\begin{table*}[t]...\end{table*}`) comparing five real, peer-reviewed studies across **Ref.**, **Year**, **Problem Addressed**, **AI Method**, **Domain Knowledge**, **Dataset / Evaluation**, **Key Findings**, and **Limitations**, followed by an explicit synthesis progressing from **Existing Research → Limitations → Research Gap → DietSense**.

#### Scenario: Fabricated or non-traceable table rows in before-draft
- **WHEN** `before/main.tex` contains placeholder or unverifiable summary table entries (e.g., unnamed `[1]–[5]` studies without real authors, venues, or BibTeX keys) or uses a single-column `tabular` that overflows the IEEE column margin
- **THEN** the Reviewer Agent SHALL flag both the citation integrity failure and the column-overflow defect, replacing it in `after/main.tex` with a properly sized `table*` citing Fridolfsson et al. (2025), Hua et al. / NutriBench (2025), Yang et al. / ChatDiet (2024), Evenepoel et al. (2020), and Korpusik & Glass (2017)
