# QuestionValidator

A beginner-friendly Python project that validates exam questions stored in a JSON file. It checks required fields, verifies data types, detects empty question text, and reports validation errors.

## ✨ Features

- 📂 Loads questions from a JSON file.
- ✅ Checks whether all required fields are present.
- 🔍 Validates field data types.
- 📝 Detects empty or whitespace-only question text.
- ⚠️ Handles missing files and malformed JSON.
- 📊 Reports valid and invalid question counts.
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
|---|---|
| `subject` | String (`str`) |
| `year` | Integer (`int`) |
| `marks` | Integer (`int`) |
| `text` | String (`str`) |

### Additional Validation

- All required fields must be present.
- Each field must have the correct data type.
- Question text must not be empty.
- Question text must not contain only whitespace characters.

## 💡 Concepts Demonstrated

This project demonstrates fundamental Python programming concepts:

- Python functions and dictionaries.
- JSON parsing and file handling.
- Type checking and data validation.
- Exception handling.
- Unit testing with `unittest`.
- Python project and environment management with `uv`.

## 🔮 Future Improvements

- Add support for more validation rules.
- Generate detailed validation reports.
- Support multiple input files.
- Introduce schema-based validation.

## 👨‍💻 Author

Developed as a Python learning project.

If you find this project useful, feel free to explore, modify, and improve it!