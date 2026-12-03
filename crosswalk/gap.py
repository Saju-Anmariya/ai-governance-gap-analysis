"""
Gap analysis logic: which requirements apply to an organisation, how mature it is,
and which gaps to close first.
"""

from __future__ import annotations

from datetime import date

from .data import FRAMEWORKS, MATURITY, REQUIREMENTS, THEMES

DEFAULT_PROFILE = {
    "organisation": "Our organisation",
    "role": "deployer",        # "provider", "deployer" or "both"
    "high_risk": False,        # has at least one high-risk AI system
    "gpai": False,             # provides a general-purpose AI model
    "transparency": False,     # has chatbots or generative AI (Art. 50)
    "workplace": False,        # uses high-risk AI on its own employees
    "personal_data": True,     # AI systems process personal data
}


# --------------------------------------------------------------------------- applicability
def applies(req: dict, profile: dict) -> bool:
    """Does this requirement apply to an organisation with this profile?"""
    role = profile.get("role", "deployer")
    if req["applies_to"] != "all" and role != "both" and role != req["applies_to"]:
        return False

    scope = req["scope"]
    if scope == "high_risk" and not profile.get("high_risk"):
        return False
    if scope == "gpai" and not profile.get("gpai"):
        return False
    if scope == "transparency" and not profile.get("transparency"):
        return False
    if scope == "workplace" and not (profile.get("workplace") and profile.get("high_risk")):
        return False

    if req["id"] == "R11" and not profile.get("personal_data", True):
        return False
    return True


def applicable_requirements(profile: dict) -> list[dict]:
    return [r for r in REQUIREMENTS if applies(r, profile)]


def profile_from_register(register: list[dict], organisation: str = "Our organisation") -> dict:
    """
    Build a profile from an AI system register exported by the
    'ai-act-risk-classifier' project (list of {name, answers}).
    """
    profile = dict(DEFAULT_PROFILE, organisation=organisation, personal_data=False)
    roles = set()
    for system in register:
        a = system.get("answers", {})
        if not a.get("is_ai_system", True) or a.get("excluded_scope"):
            continue
        roles.add(a.get("role", "deployer"))
        exception = bool(a.get("art6_3_conditions")) and not a.get("profiling")
        is_high = (a.get("annex_i_product") or (a.get("annex_iii") and not exception)) and not a.get("prohibited")
        if is_high:
            profile["high_risk"] = True
            if a.get("workplace_use"):
                profile["workplace"] = True
        if a.get("transparency"):
            profile["transparency"] = True
        if a.get("gpai_provider"):
            profile["gpai"] = True
        if a.get("personal_data"):
            profile["personal_data"] = True

    if "both" in roles or {"provider", "deployer"} <= roles:
        profile["role"] = "both"
    elif roles:
        profile["role"] = roles.pop()
    return profile


# --------------------------------------------------------------------------- scoring
def urgency(due: str, today: date | None = None) -> float:
    """4 = legal duty already applies (overdue), 2 = applies within 12 months, 1.5 = later, 1 = good practice only."""
    if not due:
        return 1.0
    today = today or date.today()
    d = date.fromisoformat(due)
    if d <= today:
        return 4.0
    if (d - today).days <= 365:
        return 2.0
    return 1.5


def priority_label(score: float) -> str:
    if score >= 6:
        return "Critical"
    if score >= 4:
        return "High"
    if score >= 2:
        return "Medium"
    if score > 0:
        return "Low"
    return "Done"


def analyse(profile: dict, answers: dict, today: date | None = None) -> dict:
    """
    answers: {requirement_id: {"maturity": 0-3, "owner": str, "evidence": str}}
    Returns readiness figures and a prioritised gap list.
    """
    reqs = applicable_requirements(profile)
    rows = []
    for r in reqs:
        ans = answers.get(r["id"], {})
        m = int(ans.get("maturity", 0))
        m = max(0, min(3, m))
        score = (3 - m) * urgency(r["due"], today)
        rows.append({
            **r,
            "maturity": m,
            "maturity_label": MATURITY[m],
            "owner": ans.get("owner", ""),
            "evidence_found": ans.get("evidence", ""),
            "score": round(score, 1),
            "priority": priority_label(score),
        })

    def pct(items):
        return round(100 * sum(i["maturity"] for i in items) / (3 * len(items))) if items else None

    frameworks = {}
    for key, name in FRAMEWORKS.items():
        mapped = [x for x in rows if x[key] not in ("-", "") and not x[key].startswith("No direct")]
        frameworks[name] = {"readiness": pct(mapped), "requirements": len(mapped)}

    themes = {}
    for t in THEMES:
        items = [x for x in rows if x["theme"] == t]
        if items:
            themes[t] = pct(items)

    gaps = sorted([x for x in rows if x["maturity"] < 3], key=lambda x: (-x["score"], x["due"] or "9999", x["id"]))
    return {
        "profile": profile,
        "overall": pct(rows),
        "applicable": len(rows),
        "not_applicable": len(REQUIREMENTS) - len(rows),
        "frameworks": frameworks,
        "themes": themes,
        "rows": rows,
        "gaps": gaps,
    }


# --------------------------------------------------------------------------- reports
DISCLAIMER = (
    "_Simplified self-assessment based on Regulation (EU) 2024/1689 as amended by Regulation (EU) 2026/1744, "
    "ISO/IEC 42001:2023 and the GDPR. It is not legal advice and not a certification audit._"
)


def gap_report(result: dict, today: date | None = None) -> str:
    p = result["profile"]
    today = today or date.today()
    lines = [
        f"# AI Governance Gap Analysis - {p.get('organisation', '')}",
        "",
        f"Assessment date: {today.isoformat()}",
        "",
        DISCLAIMER,
        "",
        "## Profile",
        "",
        f"- Role under the AI Act: **{p['role']}**",
        f"- High-risk AI systems: **{'yes' if p.get('high_risk') else 'no'}**",
        f"- Chatbots / generative AI (Art. 50): **{'yes' if p.get('transparency') else 'no'}**",
        f"- Provides a general-purpose AI model: **{'yes' if p.get('gpai') else 'no'}**",
        f"- High-risk AI used on employees: **{'yes' if p.get('workplace') else 'no'}**",
        f"- Processes personal data with AI: **{'yes' if p.get('personal_data') else 'no'}**",
        "",
        f"{result['applicable']} of {result['applicable'] + result['not_applicable']} requirements apply.",
        "",
        "## Readiness",
        "",
        f"**Overall: {result['overall']}%**",
        "",
        "| Framework | Readiness | Requirements |",
        "|---|---|---|",
    ]
    for name, f in result["frameworks"].items():
        lines.append(f"| {name} | {f['readiness'] if f['readiness'] is not None else '-'}% | {f['requirements']} |")

    lines += ["", "| Theme | Readiness |", "|---|---|"]
    lines += [f"| {t} | {v}% |" for t, v in result["themes"].items()]

    lines += ["", "## Prioritised gaps", "",
              "| Priority | ID | Requirement | Maturity | AI Act | ISO/IEC 42001 | GDPR | Due | Owner |",
              "|---|---|---|---|---|---|---|---|---|"]
    for g in result["gaps"]:
        lines.append(
            f"| {g['priority']} | {g['id']} | {g['title']} | {g['maturity']} - {g['maturity_label']} | "
            f"{g['ai_act']} | {g['iso']} | {g['gdpr']} | {g['due'] or '-'} | {g['owner'] or '-'} |"
        )

    lines += ["", "## Evidence to collect for each gap", ""]
    for g in result["gaps"]:
        lines.append(f"- **{g['id']} {g['title']}:** {g['evidence']}")
    return "\n".join(lines) + "\n"


def crosswalk_markdown() -> str:
    """The full crosswalk as a Markdown table (for docs/ on GitHub)."""
    lines = [
        "# AI Governance Crosswalk: EU AI Act ↔ ISO/IEC 42001 ↔ GDPR ↔ NIST AI RMF",
        "",
        DISCLAIMER,
        "",
        "One control can satisfy several frameworks at once. Each row is one requirement, "
        "with where it appears in each framework.",
        "",
    ]
    for theme in THEMES:
        lines += [f"## {theme}", "",
                  "| ID | Requirement | EU AI Act | ISO/IEC 42001 | GDPR | NIST AI RMF | Applies to | AI Act date |",
                  "|---|---|---|---|---|---|---|---|"]
        for r in REQUIREMENTS:
            if r["theme"] != theme:
                continue
            scope = r["applies_to"] + ("" if r["scope"] == "all" else f", {r['scope'].replace('_', '-')}")
            lines.append(f"| {r['id']} | **{r['title']}**<br>{r['what']} | {r['ai_act']} | {r['iso']} | "
                         f"{r['gdpr']} | {r['nist']} | {scope} | {r['due'] or '-'} |")
        lines.append("")
    return "\n".join(lines)
