# Evaluation Report — VisionSpark Week 1

## Test execution
Commands executed:
- `python -m unittest test_cases -v`
- `python held_out_tests.py`

### Unit tests
Exit code: 0

```text
Spreadsheet runtime warmup failed during python startup
Traceback (most recent call last):
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/patches/warm_spreadsheet_runtime_on_startup.py", line 26, in warm_spreadsheet_runtime_on_startup
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 785, in warm_spreadsheet_runtime
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 718, in _warm_feature_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 509, in _warm_drawing_and_image_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/generated/interface/models.py", line 32861, in bring_to_front
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/remote.py", line 764, in __call__
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/client.py", line 175, in call
artifact_tool.rpc.client.RemoteError: Element ordering requires an owning element collection.
test_all_categories_are_permitted (test_cases.TestStudentAssistant.test_all_categories_are_permitted) ... ok
test_both_prompt_versions_and_examples_exist (test_cases.TestStudentAssistant.test_both_prompt_versions_and_examples_exist) ... ok
test_empty_and_whitespace_messages (test_cases.TestStudentAssistant.test_empty_and_whitespace_messages) ... ok
test_invalid_json_is_rejected (test_cases.TestStudentAssistant.test_invalid_json_is_rejected) ... ok
test_json_serialization_and_schema (test_cases.TestStudentAssistant.test_json_serialization_and_schema) ... ok
test_message_mismatch_is_rejected (test_cases.TestStudentAssistant.test_message_mismatch_is_rejected) ... ok
test_message_routing (test_cases.TestStudentAssistant.test_message_routing) ... ok
test_missing_field_is_rejected (test_cases.TestStudentAssistant.test_missing_field_is_rejected) ... ok
test_non_string_input (test_cases.TestStudentAssistant.test_non_string_input) ... ok
test_wrong_category_is_rejected (test_cases.TestStudentAssistant.test_wrong_category_is_rejected) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.002s

OK

```

### Held-out tests
Exit code: 0

```text
HELD-OUT TEST RESULTS
---------------------
PASS: Can I join the college?
PASS: I need enrollment information
PASS: I want to know about my tuition payment
PASS: Can I download my fee receipt?
PASS: I need access to the science lab
PASS: How do I complete my lab experiment?
PASS: Where can I get student support?
PASS: Please guide me about college services

Total: 8 | Passed: 8 | Failed: 0
Spreadsheet runtime warmup failed during python startup
Traceback (most recent call last):
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/patches/warm_spreadsheet_runtime_on_startup.py", line 26, in warm_spreadsheet_runtime_on_startup
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 785, in warm_spreadsheet_runtime
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 718, in _warm_feature_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 509, in _warm_drawing_and_image_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/generated/interface/models.py", line 32861, in bring_to_front
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/remote.py", line 764, in __call__
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/client.py", line 175, in call
artifact_tool.rpc.client.RemoteError: Element ordering requires an owning element collection.

```

## Interpretation
The unit tests verify all four categories, JSON serialization and schema validation, empty and non-string input handling, rejection of malformed JSON, unsupported categories, missing fields, message mismatch, and availability of both prompt versions and three few-shot examples.

The held-out tests are a separate set of eight messages. The results above are from actual local execution of the included files.

## Scope note
This is an offline, deterministic keyword-routing demonstration. It constructs LLM prompts and validates JSON text, but does not call a live language model or external API.
