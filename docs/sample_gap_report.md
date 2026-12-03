# AI Governance Gap Analysis - Muster IT GmbH

Assessment date: 2026-12-03

_Simplified self-assessment based on Regulation (EU) 2024/1689 as amended by Regulation (EU) 2026/1744, ISO/IEC 42001:2023 and the GDPR. It is not legal advice and not a certification audit._

## Profile

- Role under the AI Act: **both**
- High-risk AI systems: **yes**
- Chatbots / generative AI (Art. 50): **yes**
- Provides a general-purpose AI model: **no**
- High-risk AI used on employees: **no**
- Processes personal data with AI: **yes**

23 of 25 requirements apply.

## Readiness

**Overall: 39%**

| Framework | Readiness | Requirements |
|---|---|---|
| EU AI Act | 39% | 23 |
| ISO/IEC 42001 | 41% | 22 |
| GDPR | 41% | 22 |

| Theme | Readiness |
|---|---|
| Governance & accountability | 56% |
| Inventory & risk | 75% |
| Impact & data | 33% |
| System lifecycle | 17% |
| Transparency & people | 17% |
| Monitoring & incidents | 33% |
| Suppliers & models | 33% |
| People & training | 67% |

## Prioritised gaps

| Priority | ID | Requirement | Maturity | AI Act | ISO/IEC 42001 | GDPR | Due | Owner |
|---|---|---|---|---|---|---|---|---|
| Critical | R18 | AI transparency for people | 1 - Ad hoc | Art. 50 | A.8.2, A.8.5 | Art. 13-14 | 2026-08-02 | Customer Service |
| Critical | R10 | Bias detection and correction | 0 - Not started | Art. 10(2)(f)-(g), Art. 10(5) | A.7.4; A.5.4 | Art. 9 (special categories of data) | 2027-12-02 | - |
| Critical | R12 | Technical documentation | 0 - Not started | Art. 11, Annex IV | A.6.2.3, A.6.2.7 | Art. 5(2) (demonstrate compliance) | 2027-12-02 | - |
| Critical | R15 | Conformity assessment and EU registration | 0 - Not started | Art. 43, 47, 48, 49 | No direct equivalent (EU legal procedure) | - | 2027-12-02 | - |
| Critical | R17 | Instructions and information for users | 0 - Not started | Art. 13 | A.8.2; A.9.4 | Art. 13-14 (information to data subjects) | 2027-12-02 | - |
| Critical | R19 | Informing affected people and explaining decisions | 0 - Not started | Art. 26(11); Art. 86 | A.8.5 | Art. 15(1)(h), Art. 22(3) | 2027-12-02 | HR Recruiting |
| High | R11 | Lawful basis for personal data in AI | 2 - Defined | Art. 2(7) (GDPR stays fully applicable) | A.7.3; A.9.4 | Art. 5, Art. 6 | 2018-05-25 | Data Protection Officer |
| High | R05 | Prohibited practice screening | 2 - Defined | Art. 5 | 6.1.2; A.9.4 | Art. 5(1)(a) (lawful, fair processing) | 2025-02-02 | AI Governance Officer |
| High | R25 | AI literacy and training | 2 - Defined | Art. 4 | 7.2, 7.3; A.4.6 | Art. 39(1)(b) (awareness-raising and training) | 2025-02-02 | HR Learning |
| High | R07 | Risk management system | 1 - Ad hoc | Art. 9 | 6.1.2, 6.1.3, 8.2, 8.3 | Art. 32 (risk-based security) | 2027-12-02 | Product Engineering |
| High | R08 | Impact assessment (FRIA / AI impact) | 1 - Ad hoc | Art. 27 (FRIA for certain deployers) | 6.1.4, 8.4; A.5.2, A.5.3, A.5.4, A.5.5 | Art. 35 (Data Protection Impact Assessment) | 2027-12-02 | Data Protection Officer |
| High | R09 | Data governance and quality | 1 - Ad hoc | Art. 10 | A.7.2, A.7.3, A.7.4, A.7.5, A.7.6 | Art. 5(1)(c), (d) (data minimisation, accuracy) | 2027-12-02 | Product Engineering |
| High | R13 | Event logging | 1 - Ad hoc | Art. 12; Art. 26(6) | A.6.2.8 | Art. 32 (security of processing) | 2027-12-02 | IT Security |
| High | R14 | Accuracy, robustness and cybersecurity | 1 - Ad hoc | Art. 15 | A.6.2.4, A.6.2.5 | Art. 32 | 2027-12-02 | IT Security |
| High | R16 | Human oversight | 1 - Ad hoc | Art. 14; Art. 26(2) | A.9.2, A.9.3 | Art. 22 (no solely automated decisions with significant effects) | 2027-12-02 | HR Recruiting |
| High | R21 | Monitoring in operation | 1 - Ad hoc | Art. 72 (providers); Art. 26(5) (deployers) | A.6.2.6; 9.1 | Art. 32(1)(d) (regular testing) | 2027-12-02 | IT Security |
| High | R22 | Incident reporting | 1 - Ad hoc | Art. 73; Art. 26(5) | A.8.4; 10.2 | Art. 33-34 (breach notification) | 2027-12-02 | IT Security |
| Medium | R03 | Internal audit and management review | 0 - Not started | Art. 17(1) (QMS for high-risk providers) | 9.2, 9.3, 10.1 | Art. 24(1) (review and update measures) | - | - |
| Medium | R23 | Supplier and third-party management | 1 - Ad hoc | Art. 25 (value chain); Art. 26(1) | A.10.2, A.10.3, A.10.4 | Art. 28 (processor contracts) | - | Procurement |
| Low | R02 | Roles and responsibilities | 2 - Defined | Art. 17(1)(m) (accountability framework); Art. 26(2) (assign human oversight) | 5.3; A.3.2, A.3.3 | Art. 37-39 (Data Protection Officer) | - | Management |

## Evidence to collect for each gap

- **R18 AI transparency for people:** Chatbot disclosure text, content-marking setting
- **R10 Bias detection and correction:** Bias test results, mitigation log
- **R12 Technical documentation:** Technical file per system
- **R15 Conformity assessment and EU registration:** Declaration of conformity, EU database entry
- **R17 Instructions and information for users:** Instructions for use
- **R19 Informing affected people and explaining decisions:** Notice templates, explanation procedure
- **R11 Lawful basis for personal data in AI:** Record of processing entries for each AI use
- **R05 Prohibited practice screening:** Screening result per system in the register
- **R25 AI literacy and training:** Training material, attendance records
- **R07 Risk management system:** Risk register and treatment plan per high-risk system
- **R08 Impact assessment (FRIA / AI impact):** Completed impact assessment / FRIA / DPIA
- **R09 Data governance and quality:** Datasheets, data lineage, quality checks
- **R13 Event logging:** Logging configuration, retention setting
- **R14 Accuracy, robustness and cybersecurity:** Test reports, penetration test, accuracy metrics
- **R16 Human oversight:** Oversight procedure, named overseers, override records
- **R21 Monitoring in operation:** Monitoring plan, dashboards, corrective action log
- **R22 Incident reporting:** Incident procedure, reporting templates, incident log
- **R03 Internal audit and management review:** Audit plan, audit reports, management review minutes
- **R23 Supplier and third-party management:** Vendor assessments, AI clauses in contracts, DPAs
- **R02 Roles and responsibilities:** RACI matrix, appointment letters, concern-reporting channel
