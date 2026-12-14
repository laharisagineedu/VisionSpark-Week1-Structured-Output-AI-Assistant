
import json

# Four permitted student message categories
CATEGORIES = {
    "admission": [
        "admission", "application", "enrollment", "enrolment",
        "join", "apply"
    ],
    "fees": [
        "fee", "fees", "payment", "tuition", "receipt"
    ],
    "laboratory": [
        "lab", "laboratory", "experiment", "practical"
    ],
    "general": [
        "help", "information", "service", "support", "guidance"
    ]
}


def classify_message(message):
    """Identify the category of a student message."""

    text = message.lower()

    for category, keywords in CATEGORIES.items():
        for word in keywords:
            if word in text:
                return category

    return "general"


def create_response(message):
    """Create and validate a structured response."""

    # Validate input
    if not isinstance(message, str) or not message.strip():
        return {
            "valid": False,
            "error": "Message cannot be empty or invalid."
        }

    # Identify category
    category = classify_message(message)

    # Generate response
    responses = {
        "admission": "Please contact the admission department for application details.",
        "fees": "Please contact the accounts department for fee-related information.",
        "laboratory": "Please contact your department for laboratory assistance.",
        "general": "Your request has been received. Please contact the student service desk for assistance."
    }

    result = {
        "category": category,
        "message": message,
        "response": responses[category],
        "status": "success"
    }

    return result


def validate_json(result):
    """Check whether the response is valid JSON."""

    try:
        json_output = json.dumps(result)
        parsed_output = json.loads(json_output)

        required_fields = [
            "category",
            "message",
            "response",
            "status"
        ]

        return all(field in parsed_output for field in required_fields)

    except (TypeError, ValueError):
        return False


def main():
    print("=" * 45)
    print("STUDENT SERVICE DESK AI ASSISTANT")
    print("=" * 45)

    message = input("\nEnter your student query: ")

    result = create_response(message)

    print("\nSTRUCTURED JSON RESPONSE")
    print("-" * 30)

    if "error" in result:
        print(json.dumps(result, indent=4))
        return

    if validate_json(result):
        print(json.dumps(result, indent=4))
        print("\nJSON Validation: SUCCESS")
    else:
        print("Invalid JSON response.")


if __name__ == "__main__":
    main()
