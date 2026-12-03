"""
The crosswalk: one row per governance requirement, mapped to

- EU AI Act      Regulation (EU) 2024/1689, as amended by Regulation (EU) 2026/1744
- ISO/IEC 42001  AI management system (clauses and Annex A controls)
- GDPR           Regulation (EU) 2016/679
- NIST AI RMF    function (GOVERN, MAP, MEASURE, MANAGE)

Each row also says WHO it applies to and WHEN:

    applies_to   "all"         every organisation using or building AI
                 "provider"    organisations that develop / place AI on the market
                 "deployer"    organisations that use AI built by others
    scope        "all"         every AI system
                 "high_risk"   only if the organisation has high-risk AI systems
                 "gpai"        only if it provides a general-purpose AI model
                 "transparency" only if it has chatbots / generative AI (Art. 50)
                 "workplace"   only if AI is used on employees
    due          date the AI Act duty applies ("" = no AI Act deadline: ISO/GDPR good practice)

Simplified, educational mapping - not legal advice.
"""

THEMES = [
    "Governance & accountability",
    "Inventory & risk",
    "Impact & data",
    "System lifecycle",
    "Transparency & people",
    "Monitoring & incidents",
    "Suppliers & models",
    "People & training",
]

REQUIREMENTS = [
    # ------------------------------------------------------------------ Governance
    {
        "id": "R01", "theme": "Governance & accountability",
        "title": "AI policy",
        "what": "A management-approved AI policy that sets principles, allowed and forbidden uses, and links to other policies (security, privacy).",
        "ai_act": "Art. 17(1) (quality management system, providers of high-risk AI); Art. 4 support",
        "iso": "5.2; A.2.2, A.2.3, A.2.4",
        "gdpr": "Art. 24 (accountability, appropriate policies)",
        "nist": "GOVERN",
        "applies_to": "all", "scope": "all", "due": "",
        "evidence": "Signed AI usage policy, review date",
    },
    {
        "id": "R02", "theme": "Governance & accountability",
        "title": "Roles and responsibilities",
        "what": "Named owners for AI governance, each AI system, data protection, and a way for staff to report concerns.",
        "ai_act": "Art. 17(1)(m) (accountability framework); Art. 26(2) (assign human oversight)",
        "iso": "5.3; A.3.2, A.3.3",
        "gdpr": "Art. 37-39 (Data Protection Officer)",
        "nist": "GOVERN",
        "applies_to": "all", "scope": "all", "due": "",
        "evidence": "RACI matrix, appointment letters, concern-reporting channel",
    },
    {
        "id": "R03", "theme": "Governance & accountability",
        "title": "Internal audit and management review",
        "what": "The AI management system is audited and reviewed by management at planned intervals.",
        "ai_act": "Art. 17(1) (QMS for high-risk providers)",
        "iso": "9.2, 9.3, 10.1",
        "gdpr": "Art. 24(1) (review and update measures)",
        "nist": "GOVERN",
        "applies_to": "all", "scope": "all", "due": "",
        "evidence": "Audit plan, audit reports, management review minutes",
    },
    # ------------------------------------------------------------------ Inventory & risk
    {
        "id": "R04", "theme": "Inventory & risk",
        "title": "AI system inventory",
        "what": "A complete, up-to-date register of all AI systems used or built, with owner, purpose and vendor.",
        "ai_act": "Basis for Art. 5, 6, 26, 49 (you cannot comply without knowing your systems)",
        "iso": "4.3 (scope); A.4.2",
        "gdpr": "Art. 30 (record of processing activities)",
        "nist": "MAP",
        "applies_to": "all", "scope": "all", "due": "2025-02-02",
        "evidence": "AI system register export",
    },
    {
        "id": "R05", "theme": "Inventory & risk",
        "title": "Prohibited practice screening",
        "what": "Every AI system is checked against the Art. 5 bans before use, and banned uses are stopped.",
        "ai_act": "Art. 5",
        "iso": "6.1.2; A.9.4",
        "gdpr": "Art. 5(1)(a) (lawful, fair processing)",
        "nist": "GOVERN",
        "applies_to": "all", "scope": "all", "due": "2025-02-02",
        "evidence": "Screening result per system in the register",
    },
    {
        "id": "R06", "theme": "Inventory & risk",
        "title": "Risk classification",
        "what": "Each AI system is classified (prohibited, high-risk, limited, minimal) and the reasoning is documented.",
        "ai_act": "Art. 6, Annex I, Annex III; Art. 6(4) (document 'not high-risk')",
        "iso": "6.1.2, 8.2",
        "gdpr": "Art. 35(1) (screen for high-risk processing)",
        "nist": "MAP",
        "applies_to": "all", "scope": "all", "due": "2025-02-02",
        "evidence": "Classification with article references",
    },
    {
        "id": "R07", "theme": "Inventory & risk",
        "title": "Risk management system",
        "what": "Risks to health, safety and fundamental rights are identified, evaluated and treated across the life cycle.",
        "ai_act": "Art. 9",
        "iso": "6.1.2, 6.1.3, 8.2, 8.3",
        "gdpr": "Art. 32 (risk-based security)",
        "nist": "MANAGE",
        "applies_to": "provider", "scope": "high_risk", "due": "2027-12-02",
        "evidence": "Risk register and treatment plan per high-risk system",
    },
    # ------------------------------------------------------------------ Impact & data
    {
        "id": "R08", "theme": "Impact & data",
        "title": "Impact assessment (FRIA / AI impact)",
        "what": "Impacts on people and groups are assessed before use; deployers in scope do a Fundamental Rights Impact Assessment.",
        "ai_act": "Art. 27 (FRIA for certain deployers)",
        "iso": "6.1.4, 8.4; A.5.2, A.5.3, A.5.4, A.5.5",
        "gdpr": "Art. 35 (Data Protection Impact Assessment)",
        "nist": "MAP",
        "applies_to": "all", "scope": "high_risk", "due": "2027-12-02",
        "evidence": "Completed impact assessment / FRIA / DPIA",
    },
    {
        "id": "R09", "theme": "Impact & data",
        "title": "Data governance and quality",
        "what": "Training, validation and test data are relevant, representative, documented (provenance) and prepared under defined rules.",
        "ai_act": "Art. 10",
        "iso": "A.7.2, A.7.3, A.7.4, A.7.5, A.7.6",
        "gdpr": "Art. 5(1)(c), (d) (data minimisation, accuracy)",
        "nist": "MEASURE",
        "applies_to": "provider", "scope": "high_risk", "due": "2027-12-02",
        "evidence": "Datasheets, data lineage, quality checks",
    },
    {
        "id": "R10", "theme": "Impact & data",
        "title": "Bias detection and correction",
        "what": "Data and outputs are examined for bias; special-category data is used for this only where strictly necessary.",
        "ai_act": "Art. 10(2)(f)-(g), Art. 10(5)",
        "iso": "A.7.4; A.5.4",
        "gdpr": "Art. 9 (special categories of data)",
        "nist": "MEASURE",
        "applies_to": "provider", "scope": "high_risk", "due": "2027-12-02",
        "evidence": "Bias test results, mitigation log",
    },
    {
        "id": "R11", "theme": "Impact & data",
        "title": "Lawful basis for personal data in AI",
        "what": "Every AI use of personal data has a documented legal basis and purpose, and only the minimum data is used.",
        "ai_act": "Art. 2(7) (GDPR stays fully applicable)",
        "iso": "A.7.3; A.9.4",
        "gdpr": "Art. 5, Art. 6",
        "nist": "GOVERN",
        "applies_to": "all", "scope": "all", "due": "2018-05-25",
        "evidence": "Record of processing entries for each AI use",
    },
    # ------------------------------------------------------------------ System lifecycle
    {
        "id": "R12", "theme": "System lifecycle",
        "title": "Technical documentation",
        "what": "Design, development, data, testing and performance of the AI system are documented (Annex IV content).",
        "ai_act": "Art. 11, Annex IV",
        "iso": "A.6.2.3, A.6.2.7",
        "gdpr": "Art. 5(2) (demonstrate compliance)",
        "nist": "MAP",
        "applies_to": "provider", "scope": "high_risk", "due": "2027-12-02",
        "evidence": "Technical file per system",
    },
    {
        "id": "R13", "theme": "System lifecycle",
        "title": "Event logging",
        "what": "The system records events automatically, and deployers keep the logs for at least six months.",
        "ai_act": "Art. 12; Art. 26(6)",
        "iso": "A.6.2.8",
        "gdpr": "Art. 32 (security of processing)",
        "nist": "MEASURE",
        "applies_to": "all", "scope": "high_risk", "due": "2027-12-02",
        "evidence": "Logging configuration, retention setting",
    },
    {
        "id": "R14", "theme": "System lifecycle",
        "title": "Accuracy, robustness and cybersecurity",
        "what": "The system is verified and validated before release and protected against errors, manipulation and attacks.",
        "ai_act": "Art. 15",
        "iso": "A.6.2.4, A.6.2.5",
        "gdpr": "Art. 32",
        "nist": "MEASURE",
        "applies_to": "provider", "scope": "high_risk", "due": "2027-12-02",
        "evidence": "Test reports, penetration test, accuracy metrics",
    },
    {
        "id": "R15", "theme": "System lifecycle",
        "title": "Conformity assessment and EU registration",
        "what": "High-risk systems pass conformity assessment, get the EU declaration and CE marking, and are registered in the EU database.",
        "ai_act": "Art. 43, 47, 48, 49",
        "iso": "No direct equivalent (EU legal procedure)",
        "gdpr": "-",
        "nist": "-",
        "applies_to": "provider", "scope": "high_risk", "due": "2027-12-02",
        "evidence": "Declaration of conformity, EU database entry",
    },
    # ------------------------------------------------------------------ Transparency & people
    {
        "id": "R16", "theme": "Transparency & people",
        "title": "Human oversight",
        "what": "Competent people with authority can understand, monitor, override and stop the AI system.",
        "ai_act": "Art. 14; Art. 26(2)",
        "iso": "A.9.2, A.9.3",
        "gdpr": "Art. 22 (no solely automated decisions with significant effects)",
        "nist": "MANAGE",
        "applies_to": "all", "scope": "high_risk", "due": "2027-12-02",
        "evidence": "Oversight procedure, named overseers, override records",
    },
    {
        "id": "R17", "theme": "Transparency & people",
        "title": "Instructions and information for users",
        "what": "Deployers and users get clear instructions on intended use, limits and performance.",
        "ai_act": "Art. 13",
        "iso": "A.8.2; A.9.4",
        "gdpr": "Art. 13-14 (information to data subjects)",
        "nist": "MAP",
        "applies_to": "provider", "scope": "high_risk", "due": "2027-12-02",
        "evidence": "Instructions for use",
    },
    {
        "id": "R18", "theme": "Transparency & people",
        "title": "AI transparency for people",
        "what": "People know when they talk to AI or see AI-generated or manipulated content; generated content is marked.",
        "ai_act": "Art. 50",
        "iso": "A.8.2, A.8.5",
        "gdpr": "Art. 13-14",
        "nist": "MAP",
        "applies_to": "all", "scope": "transparency", "due": "2026-08-02",
        "evidence": "Chatbot disclosure text, content-marking setting",
    },
    {
        "id": "R19", "theme": "Transparency & people",
        "title": "Informing affected people and explaining decisions",
        "what": "People subject to AI-supported decisions are informed and can get an explanation.",
        "ai_act": "Art. 26(11); Art. 86",
        "iso": "A.8.5",
        "gdpr": "Art. 15(1)(h), Art. 22(3)",
        "nist": "MANAGE",
        "applies_to": "deployer", "scope": "high_risk", "due": "2027-12-02",
        "evidence": "Notice templates, explanation procedure",
    },
    {
        "id": "R20", "theme": "Transparency & people",
        "title": "Workers and works council",
        "what": "Workers' representatives and affected employees are informed (and in Germany the works council co-determines) before AI is used at the workplace.",
        "ai_act": "Art. 26(7)",
        "iso": "A.8.5",
        "gdpr": "Art. 88 (employment context); German BetrVG Section 87(1) no. 6",
        "nist": "GOVERN",
        "applies_to": "deployer", "scope": "workplace", "due": "2027-12-02",
        "evidence": "Works agreement (Betriebsvereinbarung), employee notice",
    },
    # ------------------------------------------------------------------ Monitoring & incidents
    {
        "id": "R21", "theme": "Monitoring & incidents",
        "title": "Monitoring in operation",
        "what": "Performance and risks are monitored after release, and problems lead to corrective action.",
        "ai_act": "Art. 72 (providers); Art. 26(5) (deployers)",
        "iso": "A.6.2.6; 9.1",
        "gdpr": "Art. 32(1)(d) (regular testing)",
        "nist": "MEASURE",
        "applies_to": "all", "scope": "high_risk", "due": "2027-12-02",
        "evidence": "Monitoring plan, dashboards, corrective action log",
    },
    {
        "id": "R22", "theme": "Monitoring & incidents",
        "title": "Incident reporting",
        "what": "Serious AI incidents are reported to the authority; data breaches within 72 hours; incidents are communicated to those affected.",
        "ai_act": "Art. 73; Art. 26(5)",
        "iso": "A.8.4; 10.2",
        "gdpr": "Art. 33-34 (breach notification)",
        "nist": "MANAGE",
        "applies_to": "all", "scope": "high_risk", "due": "2027-12-02",
        "evidence": "Incident procedure, reporting templates, incident log",
    },
    # ------------------------------------------------------------------ Suppliers & models
    {
        "id": "R23", "theme": "Suppliers & models",
        "title": "Supplier and third-party management",
        "what": "Responsibilities with AI vendors are agreed in contracts; vendors are assessed before purchase.",
        "ai_act": "Art. 25 (value chain); Art. 26(1)",
        "iso": "A.10.2, A.10.3, A.10.4",
        "gdpr": "Art. 28 (processor contracts)",
        "nist": "GOVERN",
        "applies_to": "all", "scope": "all", "due": "",
        "evidence": "Vendor assessments, AI clauses in contracts, DPAs",
    },
    {
        "id": "R24", "theme": "Suppliers & models",
        "title": "General-purpose AI model obligations",
        "what": "Model documentation, information for downstream providers, copyright policy and training-content summary.",
        "ai_act": "Art. 53 (and Art. 55 for systemic-risk models)",
        "iso": "A.6.2.7; A.10.4",
        "gdpr": "Art. 5(1)(b) (purpose limitation of training data)",
        "nist": "GOVERN",
        "applies_to": "provider", "scope": "gpai", "due": "2025-08-02",
        "evidence": "Model card, copyright policy, published training summary",
    },
    # ------------------------------------------------------------------ People & training
    {
        "id": "R25", "theme": "People & training",
        "title": "AI literacy and training",
        "what": "Staff and others operating AI on the organisation's behalf get training suited to their role.",
        "ai_act": "Art. 4",
        "iso": "7.2, 7.3; A.4.6",
        "gdpr": "Art. 39(1)(b) (awareness-raising and training)",
        "nist": "GOVERN",
        "applies_to": "all", "scope": "all", "due": "2025-02-02",
        "evidence": "Training material, attendance records",
    },
]

MATURITY = {
    0: "Not started",
    1: "Ad hoc",
    2: "Defined",
    3: "Implemented with evidence",
}

FRAMEWORKS = {
    "ai_act": "EU AI Act",
    "iso": "ISO/IEC 42001",
    "gdpr": "GDPR",
}
