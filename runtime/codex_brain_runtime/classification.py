from __future__ import annotations

from dataclasses import dataclass
import re


REQUEST_CLASSES = {
    "capture",
    "daily_sync",
    "priority_review",
    "task_update",
    "decision_support",
    "runtime_admin",
    "general_conversation",
}


@dataclass(frozen=True)
class RequestClassification:
    request_class: str
    confidence: str
    risk_level: str
    ambiguity_level: str
    capability_class: str
    memory_mutation: str
    blast_radius: str
    reasoning_basis: tuple[str, ...]

    def as_dict(self) -> dict[str, object]:
        return {
            "request_class": self.request_class,
            "confidence": self.confidence,
            "risk_level": self.risk_level,
            "ambiguity_level": self.ambiguity_level,
            "capability_class": self.capability_class,
            "memory_mutation": self.memory_mutation,
            "blast_radius": self.blast_radius,
            "reasoning_basis": list(self.reasoning_basis),
        }


def classify_request(text: str) -> RequestClassification:
    normalized = _normalize(text)
    matches: list[tuple[str, str]] = []

    if _matches(normalized, r"\b(capture|save this|remember this|clip this|add this note)\b"):
        matches.append(("capture", "capture keyword"))
    if _matches(normalized, r"\b(daily sync|start of day|end of day|daily review|morning review|close the day)\b"):
        matches.append(("daily_sync", "daily sync keyword"))
    if _matches(normalized, r"\b(priority|priorities|active priorities|what matters now|focus list)\b"):
        matches.append(("priority_review", "priority keyword"))
    if _matches(normalized, r"\b(task|todo|to-do|action item|mark .*done|complete .*task|defer|blocked)\b"):
        matches.append(("task_update", "task keyword"))
    if _matches(normalized, r"\b(decide|decision|choose|tradeoff|trade-off|roadmap|requirement|architecture)\b"):
        matches.append(("decision_support", "decision keyword"))
    if _matches(normalized, r"\b(runtime|phase|handoff|state|manifest|health|model route|model routing|provider registry|repo|repository|log|run phase)\b"):
        matches.append(("runtime_admin", "runtime/admin keyword"))

    selected = _select_class(matches)
    basis = tuple(reason for request_class, reason in matches if request_class == selected)
    if not basis:
        basis = ("no specific workflow keyword matched",)

    return _classification_for(selected, len({item[0] for item in matches}), basis, normalized)


def _normalize(text: str) -> str:
    return " ".join(text.lower().strip().split())


def _matches(text: str, pattern: str) -> bool:
    return re.search(pattern, text) is not None


def _select_class(matches: list[tuple[str, str]]) -> str:
    if not matches:
        return "general_conversation"

    priority = [
        "runtime_admin",
        "decision_support",
        "task_update",
        "priority_review",
        "daily_sync",
        "capture",
    ]
    matched_classes = {request_class for request_class, _reason in matches}
    for request_class in priority:
        if request_class in matched_classes:
            return request_class
    return matches[0][0]


def _classification_for(
    request_class: str,
    match_count: int,
    basis: tuple[str, ...],
    normalized: str,
) -> RequestClassification:
    ambiguity = "medium" if match_count > 1 else "low"
    confidence = "medium" if match_count > 1 else "high"

    if request_class == "capture":
        return RequestClassification(request_class, confidence, "low", ambiguity, "local_write_candidate", "capture_candidate", "local_artifact", basis)
    if request_class == "daily_sync":
        return RequestClassification(request_class, confidence, "medium", ambiguity, "local_read", "review_candidate", "multi_artifact", basis)
    if request_class == "priority_review":
        return RequestClassification(request_class, confidence, "medium", ambiguity, "local_read", "visibility_update_candidate", "multi_artifact", basis)
    if request_class == "task_update":
        return RequestClassification(request_class, confidence, "medium", ambiguity, "local_write_candidate", "task_state_candidate", "local_artifact", basis)
    if request_class == "decision_support":
        return RequestClassification(request_class, confidence, "high", ambiguity, "local_read", "proposal_candidate", "project_runtime", basis)
    if request_class == "runtime_admin":
        risk = "high" if _matches(normalized, r"\b(policy|capability|provider registry|model routing|architecture)\b") else "medium"
        blast = "project_runtime" if risk == "high" else "multi_artifact"
        effort_basis = basis + (("runtime-shaping term present",) if risk == "high" else ())
        return RequestClassification(request_class, confidence, risk, ambiguity, "local_read", "none", blast, effort_basis)
    return RequestClassification(request_class, confidence, "low", ambiguity, "none", "none", "ephemeral", basis)
