# VisionSpark Week 1 — Structured Output AI Assistant

## Project overview
A Python student-service-desk message router. It classifies messages into exactly four permitted categories: **admission**, **fees**, **laboratory**, and **general**. It demonstrates prompt engineering, JSON serialization/parsing, schema validation, and error handling.

## Assignment deliverables
- `main.py`: message routing, prompt construction, JSON parsing, and validation.
- `prompts.py`: two prompt versions and three few-shot examples.
- `test_cases.py`: unit tests for routing, JSON schema, malformed output, invalid input, and prompt examples.
- `held_out_tests.py`: separate held-out message set.
- `evaluation_report.md`: test commands and results.

## Requirements
- Python 3.8 or newer
- No third-party packages required

## Run the assistant
```bash
python main.py
```
Enter a student query. Type `exit` to stop.

## Run tests
```bash
python -m unittest test_cases -v
python held_out_tests.py
```

## Output format
Successful response:
```json
{
  "category": "laboratory",
  "message": "Where is the computer laboratory?",
  "response": "Please contact your department or laboratory in-charge for lab access and practical assistance.",
  "status": "success"
}
```

Invalid input returns a JSON error object:
```json
{
  "status": "error",
  "error": "Message must be a non-empty string."
}
```

## Implementation note
This is an **offline demonstration**. The two prompts and few-shot examples are prepared for an LLM-based implementation, and `parse_and_validate_json()` validates JSON text returned by a model. The runnable assistant uses a deterministic local keyword router so it works without an API key. It does not claim to call a live LLM.

## Limitations
Keyword routing may not understand every paraphrase or ambiguous message. Responses are predefined and intentionally avoid inventing college-specific policies or contact details.
