# AI Governance Crosswalk: EU AI Act ↔ ISO/IEC 42001 ↔ GDPR ↔ NIST AI RMF

_Simplified self-assessment based on Regulation (EU) 2024/1689 as amended by Regulation (EU) 2026/1744, ISO/IEC 42001:2023 and the GDPR. It is not legal advice and not a certification audit._

One control can satisfy several frameworks at once. Each row is one requirement, with where it appears in each framework.

## Governance & accountability

| ID | Requirement | EU AI Act | ISO/IEC 42001 | GDPR | NIST AI RMF | Applies to | AI Act date |
|---|---|---|---|---|---|---|---|
| R01 | **AI policy**<br>A management-approved AI policy that sets principles, allowed and forbidden uses, and links to other policies (security, privacy). | Art. 17(1) (quality management system, providers of high-risk AI); Art. 4 support | 5.2; A.2.2, A.2.3, A.2.4 | Art. 24 (accountability, appropriate policies) | GOVERN | all | - |
| R02 | **Roles and responsibilities**<br>Named owners for AI governance, each AI system, data protection, and a way for staff to report concerns. | Art. 17(1)(m) (accountability framework); Art. 26(2) (assign human oversight) | 5.3; A.3.2, A.3.3 | Art. 37-39 (Data Protection Officer) | GOVERN | all | - |
| R03 | **Internal audit and management review**<br>The AI management system is audited and reviewed by management at planned intervals. | Art. 17(1) (QMS for high-risk providers) | 9.2, 9.3, 10.1 | Art. 24(1) (review and update measures) | GOVERN | all | - |

## Inventory & risk

| ID | Requirement | EU AI Act | ISO/IEC 42001 | GDPR | NIST AI RMF | Applies to | AI Act date |
|---|---|---|---|---|---|---|---|
| R04 | **AI system inventory**<br>A complete, up-to-date register of all AI systems used or built, with owner, purpose and vendor. | Basis for Art. 5, 6, 26, 49 (you cannot comply without knowing your systems) | 4.3 (scope); A.4.2 | Art. 30 (record of processing activities) | MAP | all | 2025-02-02 |
| R05 | **Prohibited practice screening**<br>Every AI system is checked against the Art. 5 bans before use, and banned uses are stopped. | Art. 5 | 6.1.2; A.9.4 | Art. 5(1)(a) (lawful, fair processing) | GOVERN | all | 2025-02-02 |
| R06 | **Risk classification**<br>Each AI system is classified (prohibited, high-risk, limited, minimal) and the reasoning is documented. | Art. 6, Annex I, Annex III; Art. 6(4) (document 'not high-risk') | 6.1.2, 8.2 | Art. 35(1) (screen for high-risk processing) | MAP | all | 2025-02-02 |
| R07 | **Risk management system**<br>Risks to health, safety and fundamental rights are identified, evaluated and treated across the life cycle. | Art. 9 | 6.1.2, 6.1.3, 8.2, 8.3 | Art. 32 (risk-based security) | MANAGE | provider, high-risk | 2027-12-02 |

## Impact & data

| ID | Requirement | EU AI Act | ISO/IEC 42001 | GDPR | NIST AI RMF | Applies to | AI Act date |
|---|---|---|---|---|---|---|---|
| R08 | **Impact assessment (FRIA / AI impact)**<br>Impacts on people and groups are assessed before use; deployers in scope do a Fundamental Rights Impact Assessment. | Art. 27 (FRIA for certain deployers) | 6.1.4, 8.4; A.5.2, A.5.3, A.5.4, A.5.5 | Art. 35 (Data Protection Impact Assessment) | MAP | all, high-risk | 2027-12-02 |
| R09 | **Data governance and quality**<br>Training, validation and test data are relevant, representative, documented (provenance) and prepared under defined rules. | Art. 10 | A.7.2, A.7.3, A.7.4, A.7.5, A.7.6 | Art. 5(1)(c), (d) (data minimisation, accuracy) | MEASURE | provider, high-risk | 2027-12-02 |
| R10 | **Bias detection and correction**<br>Data and outputs are examined for bias; special-category data is used for this only where strictly necessary. | Art. 10(2)(f)-(g), Art. 10(5) | A.7.4; A.5.4 | Art. 9 (special categories of data) | MEASURE | provider, high-risk | 2027-12-02 |
| R11 | **Lawful basis for personal data in AI**<br>Every AI use of personal data has a documented legal basis and purpose, and only the minimum data is used. | Art. 2(7) (GDPR stays fully applicable) | A.7.3; A.9.4 | Art. 5, Art. 6 | GOVERN | all | 2018-05-25 |

## System lifecycle

| ID | Requirement | EU AI Act | ISO/IEC 42001 | GDPR | NIST AI RMF | Applies to | AI Act date |
|---|---|---|---|---|---|---|---|
| R12 | **Technical documentation**<br>Design, development, data, testing and performance of the AI system are documented (Annex IV content). | Art. 11, Annex IV | A.6.2.3, A.6.2.7 | Art. 5(2) (demonstrate compliance) | MAP | provider, high-risk | 2027-12-02 |
| R13 | **Event logging**<br>The system records events automatically, and deployers keep the logs for at least six months. | Art. 12; Art. 26(6) | A.6.2.8 | Art. 32 (security of processing) | MEASURE | all, high-risk | 2027-12-02 |
| R14 | **Accuracy, robustness and cybersecurity**<br>The system is verified and validated before release and protected against errors, manipulation and attacks. | Art. 15 | A.6.2.4, A.6.2.5 | Art. 32 | MEASURE | provider, high-risk | 2027-12-02 |
| R15 | **Conformity assessment and EU registration**<br>High-risk systems pass conformity assessment, get the EU declaration and CE marking, and are registered in the EU database. | Art. 43, 47, 48, 49 | No direct equivalent (EU legal procedure) | - | - | provider, high-risk | 2027-12-02 |

## Transparency & people

| ID | Requirement | EU AI Act | ISO/IEC 42001 | GDPR | NIST AI RMF | Applies to | AI Act date |
|---|---|---|---|---|---|---|---|
| R16 | **Human oversight**<br>Competent people with authority can understand, monitor, override and stop the AI system. | Art. 14; Art. 26(2) | A.9.2, A.9.3 | Art. 22 (no solely automated decisions with significant effects) | MANAGE | all, high-risk | 2027-12-02 |
| R17 | **Instructions and information for users**<br>Deployers and users get clear instructions on intended use, limits and performance. | Art. 13 | A.8.2; A.9.4 | Art. 13-14 (information to data subjects) | MAP | provider, high-risk | 2027-12-02 |
| R18 | **AI transparency for people**<br>People know when they talk to AI or see AI-generated or manipulated content; generated content is marked. | Art. 50 | A.8.2, A.8.5 | Art. 13-14 | MAP | all, transparency | 2026-08-02 |
| R19 | **Informing affected people and explaining decisions**<br>People subject to AI-supported decisions are informed and can get an explanation. | Art. 26(11); Art. 86 | A.8.5 | Art. 15(1)(h), Art. 22(3) | MANAGE | deployer, high-risk | 2027-12-02 |
| R20 | **Workers and works council**<br>Workers' representatives and affected employees are informed (and in Germany the works council co-determines) before AI is used at the workplace. | Art. 26(7) | A.8.5 | Art. 88 (employment context); German BetrVG Section 87(1) no. 6 | GOVERN | deployer, workplace | 2027-12-02 |

## Monitoring & incidents

| ID | Requirement | EU AI Act | ISO/IEC 42001 | GDPR | NIST AI RMF | Applies to | AI Act date |
|---|---|---|---|---|---|---|---|
| R21 | **Monitoring in operation**<br>Performance and risks are monitored after release, and problems lead to corrective action. | Art. 72 (providers); Art. 26(5) (deployers) | A.6.2.6; 9.1 | Art. 32(1)(d) (regular testing) | MEASURE | all, high-risk | 2027-12-02 |
| R22 | **Incident reporting**<br>Serious AI incidents are reported to the authority; data breaches within 72 hours; incidents are communicated to those affected. | Art. 73; Art. 26(5) | A.8.4; 10.2 | Art. 33-34 (breach notification) | MANAGE | all, high-risk | 2027-12-02 |

## Suppliers & models

| ID | Requirement | EU AI Act | ISO/IEC 42001 | GDPR | NIST AI RMF | Applies to | AI Act date |
|---|---|---|---|---|---|---|---|
| R23 | **Supplier and third-party management**<br>Responsibilities with AI vendors are agreed in contracts; vendors are assessed before purchase. | Art. 25 (value chain); Art. 26(1) | A.10.2, A.10.3, A.10.4 | Art. 28 (processor contracts) | GOVERN | all | - |
| R24 | **General-purpose AI model obligations**<br>Model documentation, information for downstream providers, copyright policy and training-content summary. | Art. 53 (and Art. 55 for systemic-risk models) | A.6.2.7; A.10.4 | Art. 5(1)(b) (purpose limitation of training data) | GOVERN | provider, gpai | 2025-08-02 |

## People & training

| ID | Requirement | EU AI Act | ISO/IEC 42001 | GDPR | NIST AI RMF | Applies to | AI Act date |
|---|---|---|---|---|---|---|---|
| R25 | **AI literacy and training**<br>Staff and others operating AI on the organisation's behalf get training suited to their role. | Art. 4 | 7.2, 7.3; A.4.6 | Art. 39(1)(b) (awareness-raising and training) | GOVERN | all | 2025-02-02 |
