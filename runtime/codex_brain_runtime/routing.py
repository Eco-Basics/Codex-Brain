from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .classification import RequestClassification
from .config import RuntimeConfig
from .context_packet import ContextPacket


@dataclass(frozen=True)
class ModelRoute:
    task_class: str
    risk_level: str
    ambiguity_level: str
    blast_radius: str
    capability_class: str
    selected_tier: str
    reasoning_effort: str
    provider: str
    model: str
    routing_reason: str
    verification_gates: tuple[str, ...]
    fallback_tier: str | None
    route_available: bool

    def as_dict(self) -> dict[str, Any]:
        return {
            "task_class": self.task_class,
            "risk_level": self.risk_level,
            "ambiguity_level": self.ambiguity_level,
            "blast_radius": self.blast_radius,
            "capability_class": self.capability_class,
            "selected_tier": self.selected_tier,
            "reasoning_effort": self.reasoning_effort,
            "provider": self.provider,
            "model": self.model,
            "routing_reason": self.routing_reason,
            "verification_gates": list(self.verification_gates),
            "fallback_tier": self.fallback_tier,
            "route_available": self.route_available,
        }


DEFAULT_ROUTE_BY_CLASS = {
    "capture": ("economy", "low"),
    "daily_sync": ("standard", "medium"),
    "priority_review": ("standard", "medium"),
    "task_update": ("standard", "medium"),
    "decision_support": ("strong", "high"),
    "runtime_admin": ("standard", "medium"),
    "general_conversation": ("standard", "medium"),
}


def choose_route(config: RuntimeConfig, packet: ContextPacket) -> ModelRoute:
    classification = RequestClassification(
        request_class=str(packet.classification["request_class"]),
        confidence=str(packet.classification["confidence"]),
        risk_level=str(packet.classification["risk_level"]),
        ambiguity_level=str(packet.classification["ambiguity_level"]),
        capability_class=str(packet.classification["capability_class"]),
        memory_mutation=str(packet.classification["memory_mutation"]),
        blast_radius=str(packet.classification["blast_radius"]),
        reasoning_basis=tuple(str(item) for item in packet.classification["reasoning_basis"]),
    )
    tier, effort = _tier_and_effort(classification)
    registry_route = _registry_route(config, tier)
    available = registry_route is not None
    if registry_route is None:
        registry_route = {"tier": tier, "provider": "unconfigured", "model": "unconfigured", "fallback_tier": None}

    return ModelRoute(
        task_class=classification.request_class,
        risk_level=classification.risk_level,
        ambiguity_level=classification.ambiguity_level,
        blast_radius=classification.blast_radius,
        capability_class=classification.capability_class,
        selected_tier=tier,
        reasoning_effort=effort,
        provider=str(registry_route.get("provider", "unconfigured")),
        model=str(registry_route.get("model", "unconfigured")),
        routing_reason=_routing_reason(classification, tier, effort),
        verification_gates=_verification_gates(classification),
        fallback_tier=registry_route.get("fallback_tier"),
        route_available=available,
    )


def _tier_and_effort(classification: RequestClassification) -> tuple[str, str]:
    tier, effort = DEFAULT_ROUTE_BY_CLASS.get(classification.request_class, ("standard", "medium"))
    if classification.risk_level == "high" and tier == "standard":
        return "strong", "high"
    if classification.ambiguity_level == "medium" and effort in {"low", "medium"}:
        return tier, "medium"
    return tier, effort


def _registry_route(config: RuntimeConfig, tier: str) -> dict[str, Any] | None:
    for route in config.model_registry.get("routes", []):
        if route.get("tier") == tier and route.get("availability") in {"available", "configured"}:
            return dict(route)
    return None


def _routing_reason(classification: RequestClassification, tier: str, effort: str) -> str:
    basis = "; ".join(classification.reasoning_basis)
    return (
        f"{classification.request_class} classified with {classification.risk_level} risk, "
        f"{classification.ambiguity_level} ambiguity, and {classification.blast_radius} blast radius; "
        f"selected {tier}/{effort}. Basis: {basis}."
    )


def _verification_gates(classification: RequestClassification) -> tuple[str, ...]:
    common = ("bounded_context_packet", "external_side_effects_disabled", "provider_registry_entry_present")
    gates_by_class = {
        "capture": ("capture_owner_check_required_before_write",),
        "daily_sync": ("daily_and_priority_owners_required_before_write",),
        "priority_review": ("visibility_owner_links_required",),
        "task_update": ("task_owner_and_state_rule_required_before_write",),
        "decision_support": ("proposal_or_confirmation_required",),
        "runtime_admin": ("runtime_contract_review_required_for_policy_change",),
        "general_conversation": ("truth_first_response",),
    }
    return common + gates_by_class.get(classification.request_class, ())
