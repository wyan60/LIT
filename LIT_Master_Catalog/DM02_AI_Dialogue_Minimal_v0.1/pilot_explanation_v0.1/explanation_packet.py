"""DM02 Pilot C v0.1: evidence-bounded dialogue packet, no LLM or DB writes."""
from __future__ import annotations
from typing import Any

SCHEMA = "lit.dialogue.explanation-packet.v0.1"
ALLOWED_EVIDENCE_STATUS = {"observed", "verified", "candidate", "unverified"}

def prepare_packet(context: dict[str, Any], knowledge: dict[str, Any],
                   question: str, observations: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    if not isinstance(context, dict) or context.get("schema") != "lit.dialogue.context.v0.1" or context.get("status") != "selected":
        raise ValueError("A valid Pilot A selection is required")
    if not isinstance(knowledge, dict) or knowledge.get("schema") != "lit.dialogue.knowledge-result.v0.1" or knowledge.get("status") != "registry_lookup_only":
        raise ValueError("An unmodified Pilot B registry result is required")
    if not isinstance(question, str) or not question.strip() or len(question) > 2000:
        raise ValueError("Question required (max 2000 chars)")
    sel = context.get("selection") or {}
    attrs = sel.get("attributes") or {}
    ref = knowledge.get("selection_ref") or {}
    if (ref.get("site_id") != context.get("site_id") or ref.get("grid") != context.get("grid") or
        ref.get("classification_version") != context.get("classification_version") or
        ref.get("z03") != attrs.get("Z03")):
        raise ValueError("Context and knowledge registry selection differ")
    levels = {d.get("level"): d for d in knowledge.get("classification", []) if isinstance(d, dict)}
    for level, band in (("major", "Major5"), ("small", "Small10"), ("fine", "Fine15")):
        if level not in levels or levels[level].get("class_id") != attrs.get(band):
            raise ValueError("Classification mismatch: " + level)
    observations = [] if observations is None else observations
    if not isinstance(observations, list) or len(observations) > 12:
        raise ValueError("At most 12 observations")
    validated = []
    for item in observations:
        if not isinstance(item, dict):
            raise ValueError("Invalid observation")
        if (not isinstance(item.get("evidence_id"), str) or not item["evidence_id"] or
            not isinstance(item.get("source_ref"), str) or not item["source_ref"] or
            item.get("status") not in ALLOWED_EVIDENCE_STATUS or
            not isinstance(item.get("statement"), str) or not item["statement"].strip()):
            raise ValueError("Observation must carry evidence ID, source, status, statement")
        validated.append({k: item[k] for k in ("evidence_id", "source_ref", "status", "statement")})
    candidate_links = knowledge.get("candidate_links", [])
    if any(d.get("status") != "unverified_candidate" for d in candidate_links):
        raise ValueError("Pilot B relations must retain unverified_candidate status")
    fine = levels["fine"]
    label = str(fine.get("label") or "名称未登録")
    evidence_ids = [v["evidence_id"] for v in validated]
    return {
        "schema": SCHEMA,
        "question": question.strip(),
        "location": {"site_id": context.get("site_id"), "grid": context.get("grid"),
                     "z03": attrs.get("Z03"), "classification_version": context.get("classification_version")},
        "registered_classification": {"fine_id": attrs["Fine15"], "fine_label": label,
                                      "major_label": levels["major"].get("label"),
                                      "small_label": levels["small"].get("label")},
        "observation_evidence": validated,
        "unverified_candidate_count_in_response": len(candidate_links),
        "interpretation": {
            "status": "not_established",
            "statement": f"登録された景観型は「{label}」ですが、分類が成立した理由や実際の土地利用・施設機能は、この辞書照会だけでは確定できません。",
            "suggested_checks": ["C11/Phase1分類の元表現・補正履歴", "H27土地利用・施設農業候補との空間照合", "対象時点・解像度・地物形状の相違を確認"],
        },
        "evidence_refs": evidence_ids,
        "human_review": {"status": "pending", "allowed_decisions": ["adopt_draft", "revise", "hold", "reject"]},
        "knowledge_write": False,
        "ai_model_called": False,
    }
