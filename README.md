# QuestionValidator

A beginner-friendly Python project that validates exam questions stored in a JSON file using Pydantic. It enforces required fields, validates data types strictly, detects empty question text, and reports structured validation errors.

## ✨ Features

- 📂 Loads questions from a JSON file.
- ✅ Validates required fields using a Pydantic model.
- 🔍 Enforces strict data types without automatic type conversion.
- 📝 Detects empty or whitespace-only question text.
- ⚠️ Handles missing files and malformed JSON.
- 📊 Reports valid and invalid question counts.
- 📋 Displays field-specific validation errors.
- 🧪 Includes unit tests using Python's built-in `unittest` framework.

## 📁 Project Structure

```text
QuestionValidator/
│
├── main.py
├── questions.json
│
├── tests/
│   └── test_validator.py
│
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## 🛠️ Requirements

- Python
- [uv](https://docs.astral.sh/uv/)
- Pydantic

## 🚀 Setup

### 1. Clone the Repository

```bash
git clone https://github.com/PiyushMishra2006/Question_Validator
```

### 2. Navigate to the Project Directory

```bash
cd QuestionValidator
```

### 3. Sync the Project Environment

```bash
uv sync
```

This installs the project dependencies, including Pydantic, using the dependency information in `pyproject.toml` and `uv.lock`.

## ▶️ Run the Project

Execute the following command:

```bash
uv run main.py
```

## 🧪 Run Tests

Run the unit tests using Python's built-in `unittest` framework:

```bash
uv run python -m unittest discover -s tests -v
```

## 📋 Validation Rules

Each question must contain the following fields:

| Field | Expected Type |
| --- | --- |
| `subject` | String (`str`) |
| `year` | Integer (`int`) |
| `marks` | Integer (`int`) |
| `text` | String (`str`) |

### Additional Validation

- All required fields must be present.
- Each field must have the correct data type.
- Strict validation prevents automatic type conversion (for example, `"2024"` is rejected when an integer is expected).
- Question text is stripped of leading and trailing whitespace.
- Question text must not be empty or contain only whitespace characters.
- Invalid questions generate structured, field-specific validation errors through Pydantic.

## 💡 Concepts Demonstrated

This project demonstrates fundamental Python programming and validation concepts:

- Python functions, dictionaries, and data structures.
- JSON parsing and file handling.
- Object-oriented programming.
- Python dataclasses and custom exceptions (earlier implementation).
- Pydantic models and schema-based validation.
- Strict type checking and field constraints.
- Exception handling.
- Structured validation error handling.
- Unit testing with `unittest`.
- Python project and environment management with `uv`.
- Git branching and collaborative development workflow.

## 🔮 Future Improvements

- Add support for more advanced validation rules.
- Generate detailed validation reports.
- Support multiple input files.
- Export validation results to JSON or CSV.
- Add command-line arguments for custom input files.

## 👨‍💻 Author

Developed as a Python learning project.

If you find this project useful, feel free to explore, modify, and improve it!
