"""
AI Governance Crosswalk & Gap Analysis
Run with:  streamlit run app.py
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import streamlit as st

from crosswalk import FRAMEWORKS, MATURITY, REQUIREMENTS, THEMES
from crosswalk.gap import DEFAULT_PROFILE, analyse, applies, crosswalk_markdown, gap_report, profile_from_register

BASE = Path(__file__).parent
SAVE_PATH = BASE / "data" / "assessment.json"
SAMPLE_PATH = BASE / "data" / "sample_assessment.json"

PAGES = ["Dashboard", "1 · Profile", "2 · Self-assessment", "Gap list", "Crosswalk", "Export"]
PRIORITY_ORDER = ["Critical", "High", "Medium", "Low"]

st.set_page_config(page_title="AI Governance Gap Analysis", page_icon="🧭", layout="wide")


# --------------------------------------------------------------------------- state
def load_assessment() -> dict:
    path = SAVE_PATH if SAVE_PATH.exists() else SAMPLE_PATH
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        data = {}
    return {"profile": {**DEFAULT_PROFILE, **data.get("profile", {})}, "answers": data.get("answers", {})}


def save() -> None:
    SAVE_PATH.parent.mkdir(parents=True, exist_ok=True)
    SAVE_PATH.write_text(json.dumps(st.session_state.assessment, indent=2, ensure_ascii=False), encoding="utf-8")


def set_profile_widgets(profile: dict) -> None:
    for k, v in profile.items():
        st.session_state[f"p_{k}"] = v


if "assessment" not in st.session_state:
    st.session_state.assessment = load_assessment()
st.session_state.setdefault("page", PAGES[0])
if st.session_state.pop("_reload_profile", False):
    set_profile_widgets(st.session_state.assessment["profile"])
# Streamlit forgets widget values on pages that are not shown, so restore them from the saved profile
for _k, _v in st.session_state.assessment["profile"].items():
    st.session_state.setdefault(f"p_{_k}", _v)

assessment = st.session_state.assessment


def on_profile_change() -> None:
    assessment["profile"] = {k: st.session_state[f"p_{k}"] for k in DEFAULT_PROFILE}
    save()


def on_answer_change(rid: str) -> None:
    assessment["answers"][rid] = {
        "maturity": st.session_state[f"m_{rid}"],
        "owner": st.session_state[f"o_{rid}"],
        "evidence": st.session_state[f"e_{rid}"],
    }
    save()


def load_sample() -> None:
    st.session_state.assessment = json.loads(SAMPLE_PATH.read_text(encoding="utf-8"))
    set_profile_widgets({**DEFAULT_PROFILE, **st.session_state.assessment["profile"]})
    for key in [k for k in st.session_state if k[:2] in ("m_", "o_", "e_")]:
        del st.session_state[key]
    save()


result = analyse(assessment["profile"], assessment["answers"])


# --------------------------------------------------------------------------- sidebar
with st.sidebar:
    st.title("🧭 AI Governance")
    st.radio("Navigate", PAGES, key="page")
    st.divider()
    st.metric("Overall readiness", f"{result['overall'] or 0}%")
    st.caption(f"{result['applicable']} of {len(REQUIREMENTS)} requirements apply to this profile.")
    st.caption("EU AI Act (incl. Digital Omnibus 2026/1744) · ISO/IEC 42001 · GDPR · NIST AI RMF")

page = st.session_state.page


# =========================================================================== Dashboard
if page == "Dashboard":
    st.title(f"AI governance readiness - {assessment['profile'].get('organisation', '')}")
    st.caption("How far the organisation is from meeting the EU AI Act, ISO/IEC 42001 and the GDPR, and what to fix first.")

    cols = st.columns(len(FRAMEWORKS) + 1)
    cols[0].metric("Overall", f"{result['overall'] or 0}%")
    for col, (name, f) in zip(cols[1:], result["frameworks"].items()):
        col.metric(name, f"{f['readiness'] if f['readiness'] is not None else '-'}%", help=f"{f['requirements']} mapped requirements")

    left, right = st.columns(2)
    with left:
        st.subheader("Readiness by theme (%)")
        themes = pd.Series(result["themes"], name="Readiness %")
        st.bar_chart(themes, horizontal=True, color="#1c7ed6")
    with right:
        st.subheader("Open gaps by priority")
        counts = pd.Series([g["priority"] for g in result["gaps"]]).value_counts().reindex(PRIORITY_ORDER, fill_value=0)
        st.bar_chart(counts.rename("Gaps"), color="#e8590c")

    st.subheader("Top 5 gaps to close first")
    top = pd.DataFrame(result["gaps"][:5])
    if top.empty:
        st.success("No open gaps.")
    else:
        st.dataframe(top[["priority", "id", "title", "maturity_label", "ai_act", "iso", "due", "owner"]].rename(columns={
            "priority": "Priority", "id": "ID", "title": "Requirement", "maturity_label": "Maturity",
            "ai_act": "EU AI Act", "iso": "ISO/IEC 42001", "due": "AI Act date", "owner": "Owner"}),
            hide_index=True)


# =========================================================================== Profile
elif page == "1 · Profile":
    st.title("Organisation profile")
    st.caption("The profile decides which requirements apply. Fill it in by hand, or import an AI system register.")

    st.text_input("Organisation name", key="p_organisation", on_change=on_profile_change)
    st.radio("Our role under the EU AI Act", ["deployer", "provider", "both"], key="p_role", horizontal=True,
             on_change=on_profile_change,
             help="Provider = we build AI or sell it under our name. Deployer = we use AI built by others.")
    c1, c2 = st.columns(2)
    c1.toggle("We have at least one high-risk AI system (Annex I or III)", key="p_high_risk", on_change=on_profile_change)
    c1.toggle("We use high-risk AI on our own employees", key="p_workplace", on_change=on_profile_change)
    c1.toggle("We have chatbots or generative AI (Art. 50)", key="p_transparency", on_change=on_profile_change)
    c2.toggle("We provide a general-purpose AI model", key="p_gpai", on_change=on_profile_change)
    c2.toggle("Our AI systems process personal data", key="p_personal_data", on_change=on_profile_change)

    st.divider()
    st.subheader("Import from the AI system register")
    st.caption("Upload the JSON exported by the AI Act Risk Classifier project. The profile is filled in automatically.")
    up = st.file_uploader("Register JSON", type="json")
    if up is not None and st.button("Use this register"):
        try:
            register = json.loads(up.read())
            assert isinstance(register, list)
            prof = profile_from_register(register, assessment["profile"].get("organisation", "Our organisation"))
            assessment["profile"] = prof
            save()
            st.session_state["_reload_profile"] = True
            st.rerun()
        except (json.JSONDecodeError, AssertionError, AttributeError):
            st.error("This is not a register export from the classifier.")

    st.info(f"**{result['applicable']}** requirements apply, **{result['not_applicable']}** do not.")


# =========================================================================== Self-assessment
elif page == "2 · Self-assessment":
    st.title("Self-assessment")
    st.caption("Rate each requirement: 0 Not started · 1 Ad hoc · 2 Defined · 3 Implemented with evidence. Changes save automatically.")
    profile = assessment["profile"]

    for theme in THEMES:
        reqs = [r for r in REQUIREMENTS if r["theme"] == theme and applies(r, profile)]
        if not reqs:
            continue
        st.subheader(theme)
        for r in reqs:
            ans = assessment["answers"].get(r["id"], {})
            st.session_state.setdefault(f"m_{r['id']}", int(ans.get("maturity", 0)))
            st.session_state.setdefault(f"o_{r['id']}", ans.get("owner", ""))
            st.session_state.setdefault(f"e_{r['id']}", ans.get("evidence", ""))
            current = MATURITY[st.session_state["m_" + r["id"]]]
            with st.expander(f"{r['id']} · {r['title']}  -  {current}"):
                st.markdown(r["what"])
                st.markdown(f"**EU AI Act:** {r['ai_act']}  \n**ISO/IEC 42001:** {r['iso']}  \n"
                            f"**GDPR:** {r['gdpr']}  \n**NIST AI RMF:** {r['nist']}  \n"
                            f"**AI Act date:** {r['due'] or 'none (good practice)'}  \n**Typical evidence:** {r['evidence']}")
                st.select_slider("Maturity", options=[0, 1, 2, 3], format_func=lambda v: f"{v} {MATURITY[v]}",
                                 key=f"m_{r['id']}", on_change=on_answer_change, args=(r["id"],))
                c1, c2 = st.columns([1, 2])
                c1.text_input("Owner", key=f"o_{r['id']}", on_change=on_answer_change, args=(r["id"],))
                c2.text_input("Evidence we have", key=f"e_{r['id']}", on_change=on_answer_change, args=(r["id"],))


# =========================================================================== Gap list
elif page == "Gap list":
    st.title("Prioritised gap list")
    st.caption("Priority = how far from 'implemented' × how urgent the legal date is (overdue duties weigh most).")
    df = pd.DataFrame(result["gaps"])
    if df.empty:
        st.success("No open gaps.")
    else:
        chosen = st.multiselect("Priority", PRIORITY_ORDER, default=PRIORITY_ORDER)
        view = df[df["priority"].isin(chosen)]
        st.dataframe(view[["priority", "id", "title", "maturity_label", "ai_act", "iso", "gdpr", "due", "owner", "evidence"]].rename(columns={
            "priority": "Priority", "id": "ID", "title": "Requirement", "maturity_label": "Maturity",
            "ai_act": "EU AI Act", "iso": "ISO/IEC 42001", "gdpr": "GDPR", "due": "AI Act date",
            "owner": "Owner", "evidence": "Evidence to collect"}), hide_index=True)


# =========================================================================== Crosswalk
elif page == "Crosswalk":
    st.title("Crosswalk: EU AI Act ↔ ISO/IEC 42001 ↔ GDPR ↔ NIST AI RMF")
    st.caption("One control can satisfy several frameworks at once. Search or filter the full mapping.")
    q = st.text_input("Search (e.g. 'Art. 26', 'A.7', 'DPIA')")
    theme = st.selectbox("Theme", ["All"] + THEMES)
    df = pd.DataFrame(REQUIREMENTS)
    if theme != "All":
        df = df[df["theme"] == theme]
    if q:
        mask = df.apply(lambda row: row.astype(str).str.contains(q, case=False, regex=False).any(), axis=1)
        df = df[mask]
    st.dataframe(df[["id", "theme", "title", "ai_act", "iso", "gdpr", "nist", "applies_to", "scope", "due"]].rename(columns={
        "id": "ID", "theme": "Theme", "title": "Requirement", "ai_act": "EU AI Act", "iso": "ISO/IEC 42001",
        "gdpr": "GDPR", "nist": "NIST AI RMF", "applies_to": "Applies to", "scope": "Scope", "due": "AI Act date"}),
        hide_index=True)


# =========================================================================== Export
elif page == "Export":
    st.title("Export")
    st.download_button("📄 Gap report (Markdown)", gap_report(result), file_name="ai_governance_gap_report.md", mime="text/markdown")
    st.download_button("📊 Gap list (CSV)", pd.DataFrame(result["rows"]).to_csv(index=False).encode("utf-8"),
                       file_name="ai_governance_gap_list.csv", mime="text/csv")
    st.download_button("🗺️ Crosswalk (Markdown)", crosswalk_markdown(), file_name="ai_governance_crosswalk.md", mime="text/markdown")
    st.download_button("💾 Assessment (JSON)", json.dumps(assessment, indent=2, ensure_ascii=False),
                       file_name="ai_governance_assessment.json", mime="application/json")
    with st.expander("Preview gap report"):
        st.markdown(gap_report(result))
    st.divider()
    st.button("Reset to sample assessment (Muster IT GmbH)", on_click=load_sample)
