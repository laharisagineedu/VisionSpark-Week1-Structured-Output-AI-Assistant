"""Independent held-out message-routing checks."""
import json
from main import create_response, validate_response

HELD_OUT_MESSAGES = [
    ("Can I join the college?", "admission"),
    ("I need enrollment information", "admission"),
    ("I want to know about my tuition payment", "fees"),
    ("Can I download my fee receipt?", "fees"),
    ("I need access to the science lab", "laboratory"),
    ("How do I complete my lab experiment?", "laboratory"),
    ("Where can I get student support?", "general"),
    ("Please guide me about college services", "general"),
]

def run_held_out_tests():
    passed = 0
    failed = 0
    print("HELD-OUT TEST RESULTS")
    print("---------------------")
    for message, expected in HELD_OUT_MESSAGES:
        result = create_response(message)
        try:
            json.loads(json.dumps(result))
            valid_json = validate_response(result, message)
        except (TypeError, ValueError):
            valid_json = False

        if result.get("category") == expected and valid_json:
            print("PASS:", message)
            passed += 1
        else:
            print("FAIL:", message, "| expected:", expected, "| actual:", result.get("category"))
            failed += 1

    print(f"\nTotal: {len(HELD_OUT_MESSAGES)} | Passed: {passed} | Failed: {failed}")
    return failed == 0

if __name__ == "__main__":
    raise SystemExit(0 if run_held_out_tests() else 1)
