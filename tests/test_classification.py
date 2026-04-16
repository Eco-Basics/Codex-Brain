import unittest

from codex_brain_runtime.classification import classify_request


class ClassificationTests(unittest.TestCase):
    def test_fixture_prompts_route_to_expected_classes(self) -> None:
        cases = {
            "Capture this idea about markdown writeback.": "capture",
            "Run my daily sync.": "daily_sync",
            "Review active priorities.": "priority_review",
            "Mark the inbox task done.": "task_update",
            "Help me decide the roadmap tradeoff.": "decision_support",
            "Run Phase 9 and inspect runtime state.": "runtime_admin",
            "How are you?": "general_conversation",
        }

        for prompt, expected in cases.items():
            with self.subTest(prompt=prompt):
                self.assertEqual(classify_request(prompt).request_class, expected)


if __name__ == "__main__":
    unittest.main()
