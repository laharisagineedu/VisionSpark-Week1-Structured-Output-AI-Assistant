"""Offline student-service-desk assistant with structured JSON validation.

This project runs without an API key. It demonstrates prompt construction,
message routing, JSON parsing, and strict response validation. The keyword
router is a local fallback; it is not a live LLM connection.
"""
from __future__ import annotations

import json
import re
from typing import Any, Optional

from prompts import PROMPT_VERSION_1, PROMPT_VERSION_2, FEW_SHOT_EXAMPLES

ALLOWED_CATEGORIES = {"admission", "fees", "laboratory", "general"}

# Use complete words/phrases to avoid accidental substring matches.
CATEGORY_TERMS = {
    "admission": (
        "admission", "application", "enrollment", "enrolment",
        "apply", "joining", "join college", "join the college", "admission form",
    ),
    "fees": (
        "fee", "fees", "payment", "tuition", "receipt", "scholarship fee",
        "pay college", "pay my",
    ),
    "laboratory": (
        "lab", "laboratory", "experiment", "practical", "equipment",
    ),
    "general": (
        "help", "information", "service", "support", "guidance",
    ),
}

RESPONSES = {
    "admission": "Please contact the admission department for application and enrollment details.",
    "fees": "Please contact the accounts department for fee payment and receipt information.",
    "laboratory": "Please contact your department or laboratory in-charge for lab access and practical assistance.",
    "general": "Your request has been received. Please contact the student service desk for further assistance.",
}


def build_prompt(message: str, version: int = 2) -> str:
    """Build a prompt containing the selected instruction and few-shot examples."""
    if not isinstance(message, str) or not message.strip():
        raise ValueError("message must be a non-empty string")
    if version == 1:
        instruction = PROMPT_VERSION_1
    elif version == 2:
        instruction = PROMPT_VERSION_2
    else:
        raise ValueError("version must be 1 or 2")

    examples = json.dumps(FEW_SHOT_EXAMPLES, ensure_ascii=False, indent=2)
    return (
        f"{instruction.strip()}\n\n"
        f"Few-shot examples:\n{examples}\n\n"
        f"Student message:\n{message.strip()}\n\n"
        "Return only the JSON object."
    )


def classify_message(message: str) -> str:
    """Route a student message to one of the four permitted categories."""
    normalized = re.sub(r"\s+", " ", message.casefold()).strip()
    # More specific categories are checked before the general fallback.
    for category in ("laboratory", "admission", "fees", "general"):
        for term in CATEGORY_TERMS[category]:
            if " " in term:
                if term in normalized:
                    return category
            elif re.search(rf"\b{re.escape(term)}\b", normalized):
                return category
    return "general"


def validate_response(data: Any, original_message: Optional[str] = None) -> bool:
    """Validate response shape, types, category, status, and message consistency."""
    if not isinstance(data, dict):
        return False

    # Error response format
    if data.get("status") == "error":
        return (
            set(data.keys()) == {"status", "error"}
            and isinstance(data.get("error"), str)
            and bool(data["error"].strip())
        )

    required = {"category", "message", "response", "status"}
    if set(data.keys()) != required:
        return False
    if data["category"] not in ALLOWED_CATEGORIES:
        return False
    if not all(isinstance(data[key], str) for key in required):
        return False
    if not data["message"].strip() or not data["response"].strip():
        return False
    if data["status"] != "success":
        return False
    if original_message is not None and data["message"] != original_message:
        return False
    return True


def parse_and_validate_json(raw_output: str, original_message: Optional[str] = None) -> dict:
    """Parse JSON text and reject malformed or schema-invalid model output."""
    if not isinstance(raw_output, str):
        raise TypeError("JSON output must be a string")
    try:
        parsed = json.loads(raw_output)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON: {exc.msg}") from exc

    if not validate_response(parsed, original_message):
        raise ValueError("JSON is valid, but the response does not match the required schema.")
    return parsed


def create_response(message: str) -> dict:
    """Create a structured response using the offline routing fallback."""
    if not isinstance(message, str) or not message.strip():
        return {"status": "error", "error": "Message must be a non-empty string."}

    clean_message = message.strip()
    category = classify_message(clean_message)
    result = {
        "category": category,
        "message": clean_message,
        "response": RESPONSES[category],
        "status": "success",
    }

    # Round-trip through JSON to demonstrate serialization and parsing.
    return parse_and_validate_json(
        json.dumps(result, ensure_ascii=False),
        original_message=clean_message,
    )


def main() -> None:
    print("=" * 52)
    print("STUDENT SERVICE DESK - STRUCTURED OUTPUT ASSISTANT")
    print("Categories: admission | fees | laboratory | general")
    print("Type 'exit' to quit.")
    print("=" * 52)

    while True:
        try:
            message = input("\nEnter your student query: ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if message.strip().casefold() in {"exit", "quit"}:
            print("Goodbye!")
            break

        result = create_response(message)
        print("\nSTRUCTURED JSON RESPONSE")
        print(json.dumps(result, indent=4, ensure_ascii=False))
        print("JSON validation:", "SUCCESS" if validate_response(result, message.strip()) else "FAILED")


if __name__ == "__main__":
    main()
