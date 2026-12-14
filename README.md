# VisionSpark-Week1-Structured-Output-AI-Assistant

# VisionSpark Week 1
## Structured Output AI Assistant

### Project Description
A Python-based Student Service Desk Assistant developed
using prompt engineering and structured JSON responses.

The assistant classifies student queries into four categories:
- Admission
- Fees
- Laboratory
- General

### Project Files

| File | Description |
|---|---|
| main.py | Main Python application |
| prompts.py | Two prompt versions and few-shot examples |
| test_cases.py | Main test dataset with 12 messages |
| held_out_tests.py | Separate held-out test dataset |
| evaluation_report.md | Testing and evaluation report |

### Requirements
- Python 3.8 or above
- No external Python packages required

### Installation

1. Install Python.
2. Download or clone this repository.
3. Open the project folder in a terminal.

### Execution Commands

Run the main application:

```bash
python main.py
```

Run the main test cases:

```bash
python -m unittest test_cases -v
```

Run the held-out test dataset:

```bash
python held_out_tests.py
```

### Execution Mode
This project currently uses an offline,
keyword-based mock implementation.

No paid API key or internet connection
is required to run the Python application.

### JSON Output
The application generates structured JSON
containing:
- category
- message
- response
- status

### Error Handling
The application checks empty messages,
invalid input types and JSON validity.

### Known Limitations
- Uses keyword-based classification.
- Does not use a real LLM.
- Responses are predefined.
- Classification may not understand every
  possible variation of a student query.

### Future Improvements
- Integrate a real language model.
- Improve classification accuracy.
- Add more test cases.
- Develop a graphical user interface.

### Author
Developed as part of the VisionSpark Week 1 Internship.
