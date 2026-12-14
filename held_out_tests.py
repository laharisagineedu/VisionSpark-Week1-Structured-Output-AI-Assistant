
import json
from main import create_response

# Separate held-out test dataset
HELD_OUT_MESSAGES = [
    ("Can I join the college?", "admission"),
    ("I need enrollment information", "admission"),
    ("I want to know about my tuition payment", "fees"),
    ("Can I download my fee receipt?", "fees"),
    ("I need access to the science lab", "laboratory"),
    ("How do I complete my lab experiment?", "laboratory"),
    ("Where can I get student support?", "general"),
    ("Please guide me about college services", "general")
]


def run_held_out_tests():
    passed = 0
    failed = 0

    print("HELD-OUT TEST RESULTS")
    print("---------------------")

    for message, expected in HELD_OUT_MESSAGES:
        result = create_response(message)

        actual = result.get("category")

        if actual == expected:
            print("PASS:", message)
            passed += 1
        else:
            print("FAIL:", message)
            print("Expected:", expected)
            print("Actual:", actual)
            failed += 1

        # Check whether the response can be converted to valid JSON
        try:
            json.loads(json.dumps(result))
        except (TypeError, ValueError):
            print("Invalid JSON output")
            failed += 1

    print("\nTotal tests:", len(HELD_OUT_MESSAGES))
    print("Passed:", passed)
    print("Failed:", failed)


if __name__ == "__main__":
    run_held_out_tests()
