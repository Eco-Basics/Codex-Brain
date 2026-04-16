from pathlib import Path
import tempfile
import unittest

from codex_brain_runtime.config import RuntimeConfig, default_model_registry
from codex_brain_runtime.context_packet import build_context_packet
from codex_brain_runtime.response import build_response_shell
from codex_brain_runtime.routing import choose_route
from codex_brain_runtime.routing_log import append_routing_log


FIXTURE_ROOT = Path(__file__).parent / "fixtures" / "sample_vault"


class ContextRoutingTests(unittest.TestCase):
    def test_runtime_admin_packet_is_bounded_and_routed(self) -> None:
        config = RuntimeConfig(
            vault_root=FIXTURE_ROOT.resolve(),
            active_phase_dir="phases/phase-9-context-routing",
            artifact_paths=("HANDOFF.md", "STATE.md"),
            logs_dir="05-system/logs",
            model_registry=default_model_registry(),
        )

        packet = build_context_packet(config, "Run Phase 9 and inspect runtime state.")
        route = choose_route(config, packet)

        self.assertEqual(packet.classification["request_class"], "runtime_admin")
        self.assertTrue(packet.active_artifacts)
        self.assertEqual(route.selected_tier, "standard")
        self.assertEqual(route.reasoning_effort, "medium")
        self.assertTrue(route.route_available)

    def test_decision_request_escalates_to_strong_high(self) -> None:
        config = RuntimeConfig(
            vault_root=FIXTURE_ROOT.resolve(),
            active_phase_dir="phases/phase-9-context-routing",
            artifact_paths=("HANDOFF.md", "STATE.md"),
            logs_dir="05-system/logs",
            model_registry={
                "routes": [
                    {
                        "tier": "strong",
                        "provider": "test-provider",
                        "model": "test-strong",
                        "availability": "configured",
                    }
                ]
            },
        )

        packet = build_context_packet(config, "Help me decide the architecture tradeoff.")
        route = choose_route(config, packet)

        self.assertEqual(route.selected_tier, "strong")
        self.assertEqual(route.reasoning_effort, "high")
        self.assertEqual(route.provider, "test-provider")

    def test_response_shell_contains_artifacts_and_confirmations(self) -> None:
        config = RuntimeConfig(
            vault_root=FIXTURE_ROOT.resolve(),
            active_phase_dir="phases/phase-9-context-routing",
            artifact_paths=("HANDOFF.md", "STATE.md"),
            logs_dir="05-system/logs",
            model_registry=default_model_registry(),
        )

        packet = build_context_packet(config, "Help me decide the roadmap tradeoff.")
        route = choose_route(config, packet)
        response = build_response_shell(packet, route)

        self.assertEqual(response["response_type"], "phase9_response_shell")
        self.assertIn("HANDOFF.md", response["artifact_links"])
        self.assertTrue(response["confirmation_prompts"])

    def test_routing_log_writes_local_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "HANDOFF.md").write_text("# Handoff\n", encoding="utf-8")
            (root / "STATE.md").write_text("# State\n", encoding="utf-8")
            (root / "05-system" / "logs").mkdir(parents=True)
            (root / "phases" / "phase-9-context-routing").mkdir(parents=True)
            (root / "phases" / "phase-9-context-routing" / "CONTEXT.md").write_text("# Context\n", encoding="utf-8")
            config = RuntimeConfig(
                vault_root=root,
                active_phase_dir="phases/phase-9-context-routing",
                artifact_paths=("HANDOFF.md", "STATE.md"),
                logs_dir="05-system/logs",
                model_registry=default_model_registry(),
            )

            packet = build_context_packet(config, "Run Phase 9.")
            route = choose_route(config, packet)
            log_path = append_routing_log(config, packet, route)

            self.assertTrue((root / log_path).exists())
            self.assertIn("external_side_effect: none", (root / log_path).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
