
import json

CATEGORIES = {
    "admission": ["admission", "application", "enrollment"],
    "fees": ["fee", "payment", "tuition"],
    "laboratory": ["lab", "laboratory", "experiment"],
    "general": ["help", "information", "service"]
}

def classify_message(message):
    text = message.lower()

    for category, keywords in CATEGORIES.items():
        if any(word in text for word in keywords):
            return category

    return "general"

def create_response(message):
    if not isinstance(message, str) or not message.strip():
        return {
            "valid": False,
            "error": "Message cannot be empty"
        }

    category = classify_message(message)

    response = {
        "category": category,
        "message": message,
        "response": "Your request has been received.",
        "status": "success"
    }

    return response


def main():
    print("STUDENT SERVICE DESK AI ASSISTANT")
    print("--------------------------------")

    message = input("Enter your message: ")

    result = create_response(message)

    try:
        json_output = json.dumps(result, indent=4)
        json.loads(json_output)
        print("\nStructured JSON Response:")
        print(json_output)

    except (TypeError, ValueError) as error:
        print("Invalid JSON:", error)


if __name__ == "__main__":
    main()
