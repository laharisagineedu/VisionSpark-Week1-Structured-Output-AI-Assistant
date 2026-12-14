
import json
import unittest

from main import create_response

# 12 valid test messages covering all four categories
TEST_MESSAGES = [
    ("I want admission details", "admission"),
    ("How to apply for college admission?", "admission"),
    ("When does enrollment start?", "admission"),

    ("How can I pay my fees?", "fees"),
    ("Tell me about tuition fees", "fees"),
    ("Where can I get my fee receipt?", "fees"),

    ("Where is the computer lab?", "laboratory"),
    ("I need laboratory information", "laboratory"),
    ("How to perform the lab experiment?", "laboratory"),

    ("I need help", "general"),
    ("Please provide information", "general"),
    ("I need student service support", "general")
]


class TestStudentAssistant(unittest.TestCase):

    def test_all_categories(self):
        for message, expected_category in TEST_MESSAGES:
            with self.subTest(message=message):
                result = create_response(message)

                self.assertEqual(
                    result["category"],
                    expected_category
                )

    def test_json_validation(self):
        for message, category in TEST_MESSAGES:
            result = create_response(message)

            json_output = json.dumps(result)
            parsed = json.loads(json_output)

            self.assertEqual(parsed["category"], category)
            self.assertIn("message", parsed)
            self.assertIn("response", parsed)
            self.assertIn("status", parsed)

    def test_empty_message(self):
        result = create_response("")
        self.assertFalse(result["valid"])

    def test_whitespace_message(self):
        result = create_response("   ")
        self.assertFalse(result["valid"])

    def test_invalid_input(self):
        result = create_response(None)
        self.assertFalse(result["valid"])

    def test_unknown_message(self):
        result = create_response("Good morning")
        self.assertEqual(result["category"], "general")


if __name__ == "__main__":
    print("Running Student Assistant Tests")
    unittest.main()
