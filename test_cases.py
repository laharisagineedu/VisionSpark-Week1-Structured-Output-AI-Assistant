"""Unit tests for the student service desk assistant."""
import json
import unittest

from main import (
    ALLOWED_CATEGORIES,
    build_prompt,
    create_response,
    parse_and_validate_json,
    validate_response,
)

TEST_MESSAGES = [
    ("I want admission details", "admission"),
    ("How do I apply for college admission?", "admission"),
    ("When does enrollment start?", "admission"),
    ("I need the admission form", "admission"),
    ("How can I pay my fees?", "fees"),
    ("Tell me about tuition fees", "fees"),
    ("Where can I get my fee receipt?", "fees"),
    ("I want to make a payment", "fees"),
    ("Where is the computer lab?", "laboratory"),
    ("I need laboratory information", "laboratory"),
    ("How do I perform the lab experiment?", "laboratory"),
    ("I need practical assistance", "laboratory"),
    ("I need help", "general"),
    ("Please provide information", "general"),
    ("I need student service support", "general"),
    ("Good morning", "general"),
]


class TestStudentAssistant(unittest.TestCase):
    def test_all_categories_are_permitted(self):
        self.assertEqual(
            ALLOWED_CATEGORIES,
            {"admission", "fees", "laboratory", "general"},
        )

    def test_message_routing(self):
        for message, expected in TEST_MESSAGES:
            with self.subTest(message=message):
                result = create_response(message)
                self.assertEqual(result["category"], expected)

    def test_json_serialization_and_schema(self):
        for message, _ in TEST_MESSAGES:
            with self.subTest(message=message):
                result = create_response(message)
                raw = json.dumps(result)
                parsed = parse_and_validate_json(raw, message)
                self.assertTrue(validate_response(parsed, message))

    def test_empty_and_whitespace_messages(self):
        for message in ("", "   ", "\n\t"):
            result = create_response(message)
            self.assertEqual(result["status"], "error")
            self.assertTrue(validate_response(result))

    def test_non_string_input(self):
        result = create_response(None)
        self.assertEqual(result["status"], "error")
        self.assertTrue(validate_response(result))

    def test_invalid_json_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_and_validate_json("{not valid json}")

    def test_wrong_category_is_rejected(self):
        raw = json.dumps({
            "category": "hostel",
            "message": "Need help",
            "response": "Contact the office.",
            "status": "success",
        })
        with self.assertRaises(ValueError):
            parse_and_validate_json(raw)

    def test_missing_field_is_rejected(self):
        raw = json.dumps({
            "category": "general",
            "message": "Need help",
            "status": "success",
        })
        with self.assertRaises(ValueError):
            parse_and_validate_json(raw)

    def test_message_mismatch_is_rejected(self):
        raw = json.dumps({
            "category": "general",
            "message": "Different message",
            "response": "Contact the service desk.",
            "status": "success",
        })
        with self.assertRaises(ValueError):
            parse_and_validate_json(raw, "Need help")

    def test_both_prompt_versions_and_examples_exist(self):
        self.assertIn("laboratory", build_prompt("Where is the lab?", 1))
        self.assertIn("laboratory", build_prompt("Where is the lab?", 2))
        from prompts import FEW_SHOT_EXAMPLES
        self.assertEqual(len(FEW_SHOT_EXAMPLES), 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
