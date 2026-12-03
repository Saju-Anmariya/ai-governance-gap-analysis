"""Tests for the crosswalk data and the gap analysis."""

import json
import re
from datetime import date
from pathlib import Path

from crosswalk import REQUIREMENTS, THEMES, analyse, applies, crosswalk_markdown, gap_report, profile_from_register
from crosswalk.gap import DEFAULT_PROFILE, urgency

DATA = Path(__file__).parents[1] / "data"
TODAY = date(2026, 12, 3)


def profile(**kw):
    return {**DEFAULT_PROFILE, **kw}


def ids(reqs):
    return {r["id"] for r in reqs}


# --- data quality -------------------------------------------------------------
def test_ids_are_unique_and_themes_valid():
    assert len(ids(REQUIREMENTS)) == len(REQUIREMENTS)
    assert all(r["theme"] in THEMES for r in REQUIREMENTS)


def test_iso_annex_a_references_exist():
    valid = {"A.2.2", "A.2.3", "A.2.4", "A.3.2", "A.3.3", "A.4.2", "A.4.3", "A.4.4", "A.4.5", "A.4.6",
             "A.5.2", "A.5.3", "A.5.4", "A.5.5", "A.6.1.2", "A.6.1.3", "A.6.2.2", "A.6.2.3", "A.6.2.4",
             "A.6.2.5", "A.6.2.6", "A.6.2.7", "A.6.2.8", "A.7.2", "A.7.3", "A.7.4", "A.7.5", "A.7.6",
             "A.8.2", "A.8.3", "A.8.4", "A.8.5", "A.9.2", "A.9.3", "A.9.4", "A.10.2", "A.10.3", "A.10.4"}
    for r in REQUIREMENTS:
        for ref in re.findall(r"A\.\d+(?:\.\d+)+", r["iso"]):
            assert ref in valid, f"{r['id']}: unknown ISO 42001 control {ref}"


def test_due_dates_are_valid():
    for r in REQUIREMENTS:
        if r["due"]:
            date.fromisoformat(r["due"])


# --- applicability ------------------------------------------------------------
def test_minimal_deployer_gets_only_baseline():
    got = ids(r for r in REQUIREMENTS if applies(r, profile()))
    assert {"R01", "R04", "R05", "R25"} <= got
    assert "R07" not in got and "R16" not in got and "R18" not in got


def test_high_risk_provider_gets_provider_duties():
    got = ids(r for r in REQUIREMENTS if applies(r, profile(role="provider", high_risk=True)))
    assert {"R07", "R09", "R12", "R15", "R16"} <= got
    assert "R19" not in got                    # deployer-only duty


def test_workplace_requires_high_risk():
    assert not applies(next(r for r in REQUIREMENTS if r["id"] == "R20"), profile(workplace=True))
    assert applies(next(r for r in REQUIREMENTS if r["id"] == "R20"), profile(workplace=True, high_risk=True))


def test_gpai_and_transparency_scopes():
    p = profile(role="provider", gpai=True, transparency=True)
    got = ids(r for r in REQUIREMENTS if applies(r, p))
    assert {"R18", "R24"} <= got


# --- scoring ------------------------------------------------------------------
def test_urgency_weights():
    assert urgency("2025-02-02", TODAY) == 4.0      # overdue
    assert urgency("2027-12-02", TODAY) == 2.0      # within 12 months
    assert urgency("2028-08-02", TODAY) == 1.5      # later
    assert urgency("", TODAY) == 1.0                # good practice only


def test_overdue_gap_ranks_first():
    r = analyse(profile(), {}, TODAY)
    assert r["gaps"][0]["priority"] == "Critical"
    assert r["gaps"][0]["due"] and r["gaps"][0]["due"] <= TODAY.isoformat()


def test_full_maturity_means_no_gaps():
    p = profile(role="both", high_risk=True)
    answers = {r["id"]: {"maturity": 3} for r in REQUIREMENTS}
    r = analyse(p, answers, TODAY)
    assert r["overall"] == 100 and r["gaps"] == []


def test_maturity_is_clamped():
    r = analyse(profile(), {"R01": {"maturity": 9}}, TODAY)
    assert next(x for x in r["rows"] if x["id"] == "R01")["maturity"] == 3


# --- register import and reports ------------------------------------------------
def test_profile_from_classifier_register():
    reg = json.loads((DATA / "sample_register_from_classifier.json").read_text())
    p = profile_from_register(reg, "Muster IT GmbH")
    assert p["role"] == "both"
    assert p["high_risk"] and p["transparency"] and p["personal_data"]
    assert not p["gpai"]


def test_sample_assessment_and_reports():
    data = json.loads((DATA / "sample_assessment.json").read_text())
    r = analyse(data["profile"], data["answers"], TODAY)
    assert 0 < r["overall"] < 100
    report = gap_report(r, TODAY)
    assert "# AI Governance Gap Analysis - Muster IT GmbH" in report
    assert "| Critical |" in report
    assert len(re.findall(r"^\| R\d\d \|", crosswalk_markdown(), re.M)) == len(REQUIREMENTS)
