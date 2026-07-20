import unittest

from backend.agents.router import classify_intent


class TestClassifyIntent(unittest.TestCase):
    def test_plan_and_device_queries(self) -> None:
        self.assertEqual(
            classify_intent("What's the difference between your Basic and Pro plans?"),
            ["product"],
        )
        self.assertEqual(
            classify_intent("How do I reset my device to factory settings?"),
            ["technical"],
        )

    def test_generalization_examples(self) -> None:
        cases = [
            ("Do you have a mobile app version?", ["product"]),
            ("Can I upgrade my subscription mid-cycle?", ["billing"]),
            ("What's your return address for exchanges?", ["faq"]),
        ]
        for query, expected in cases:
            with self.subTest(query=query):
                self.assertEqual(classify_intent(query), expected)


if __name__ == "__main__":
    unittest.main()
