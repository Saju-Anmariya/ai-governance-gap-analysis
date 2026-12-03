# 🧭 AI Governance Crosswalk & Gap Analysis

**One control, several frameworks.** This tool maps 25 AI governance requirements across the
**EU AI Act**, **ISO/IEC 42001**, the **GDPR** and the **NIST AI RMF**. It then runs a self-assessment
that shows how ready an organisation is and **which gaps to close first**.

Built with Python and Streamlit. AI Act references follow Regulation (EU) 2024/1689 as amended by the
**Digital Omnibus on AI, Regulation (EU) 2026/1744**.

> **Why this project?** Companies rarely implement one framework alone. A single AI risk assessment can
> cover Art. 9 of the AI Act, clauses 6.1.2/8.2 of ISO 42001 and Art. 35 of the GDPR at the same time.
> Mapping them once avoids duplicate work and shows where ISO 42001 is *not* enough for the AI Act.
> One example is conformity assessment and EU registration.

This is the second step of an AI governance programme. The first step is
[ai-act-risk-classifier](https://github.com/Saju-Anmariya/ai-act-risk-classifier): an AI system
register whose export can be imported here.

---

## Features

- **Crosswalk of 25 requirements in 8 themes:** each requirement is mapped to AI Act articles,
  ISO/IEC 42001 clauses and Annex A controls, GDPR articles and a NIST AI RMF function.
  It is searchable in the app and published as [`docs/crosswalk.md`](docs/crosswalk.md) and `data/crosswalk.csv`.
- **Profile-based applicability:** your role (provider/deployer), high-risk systems, chatbots or
  generative AI, GPAI models and workplace use decide which requirements apply.
- **Register import:** upload the JSON from the AI Act Risk Classifier and the profile fills itself in.
- **Self-assessment:** rate each requirement on four maturity levels and record the owner and evidence.
- **Readiness scores:** overall, per framework and per theme.
- **Prioritised gap list:** priority = maturity gap × legal urgency.
  - Overdue AI Act or GDPR duties count most.
  - Duties due within 12 months count next.
  - Good practice without a legal deadline counts least.
- **Exports:** gap report (Markdown), gap list (CSV), crosswalk (Markdown), assessment (JSON).
- **Data checks:** 13 unit tests. One test confirms every ISO/IEC 42001 Annex A reference is a real control.

## Quick start (macOS / Linux)

```bash
git clone https://github.com/Saju-Anmariya/ai-governance-gap-analysis.git
cd ai-governance-gap-analysis
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The app opens with a sample assessment for the fictional *Muster IT GmbH*. Run the tests with
`python -m pytest -q`.

## Sample result (Muster IT GmbH)

The overall readiness is **39%**: EU AI Act 39% · ISO/IEC 42001 41% · GDPR 41%.

| Priority | Gap | Why it ranks high |
|---|---|---|
| Critical | R18 AI transparency for people | Art. 50 has applied since 2 Aug 2026; the chatbot disclosure is only drafted |
| Critical | R10 Bias detection and correction | Not started; high-risk duties apply from 2 Dec 2027 |
| Critical | R12 Technical documentation | Not started (Art. 11, Annex IV) |
| Critical | R15 Conformity assessment and EU registration | Not started. ISO 42001 has **no** equivalent, so certification alone would miss it |

The full report is in [`docs/sample_gap_report.md`](docs/sample_gap_report.md).

## How scoring works

| Maturity | Meaning |
|---|---|
| 0 | Not started |
| 1 | Ad hoc: done sometimes, not documented |
| 2 | Defined: documented process, partly applied |
| 3 | Implemented with evidence |

```
priority score = (3 − maturity) × urgency

urgency = 4    legal duty already applies (overdue)
          2    applies within the next 12 months
          1.5  applies later
          1    good practice only (no legal date)

Critical ≥ 6 · High ≥ 4 · Medium ≥ 2 · Low > 0
```

Readiness % = sum of maturity ÷ (3 × number of applicable requirements).

## Project structure

```
ai-governance-gap-analysis/
├── app.py                 # Streamlit UI: dashboard, profile, self-assessment, gap list, crosswalk, export
├── crosswalk/
│   ├── data.py            # The crosswalk: 25 requirements, 4 frameworks
│   └── gap.py             # Applicability, scoring, reports, register import
├── data/
│   ├── crosswalk.csv
│   ├── sample_assessment.json
│   └── sample_register_from_classifier.json
├── docs/
│   ├── crosswalk.md
│   └── sample_gap_report.md
└── tests/test_gap.py
```

## Limitations

- This is a self-assessment, not a certification audit. Maturity scores are only as good as the evidence behind them.
- The mapping is at requirement level and is simplified. Read the original texts before you implement anything.
- ISO/IEC 42001 is a voluntary standard. It is not a harmonised standard under the AI Act and does not give presumption of conformity.

## Sources

- [Regulation (EU) 2024/1689, Artificial Intelligence Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), amended by Regulation (EU) 2026/1744
- ISO/IEC 42001:2023, Artificial intelligence management system
- [Regulation (EU) 2016/679, GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj)
- [NIST AI Risk Management Framework 1.0](https://www.nist.gov/itl/ai-risk-management-framework)

---

*Disclaimer: Educational project. It is not legal advice.*
