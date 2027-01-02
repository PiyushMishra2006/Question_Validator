# QuestionValidator

A beginner-friendly Python project that validates exam questions stored in a JSON file using Pydantic. It enforces required fields, validates data types strictly, detects empty question text, supports command-line filtering, and reports structured validation errors.

## ✨ Features

- 📂 Loads questions from a user-specified JSON file.
- ✅ Validates required fields using a Pydantic model.
- 🔍 Enforces strict data types without automatic type conversion.
- 📝 Detects empty or whitespace-only question text.
- ⚠️ Handles missing files and malformed JSON with clear error messages.
- 📊 Reports valid and invalid question counts.
- 📋 Displays field-specific validation errors with original question indices.
- 🔎 Filters questions by subject and year.
- 🔗 Supports combining multiple command-line filters.
- 🧪 Includes automated tests using pytest.
- 📁 Separates models, data loading, validation, and CLI logic into dedicated modules.
- 🛠️ Uses Ruff for Python linting and code formatting.
- 🧩 Includes experimental scripts for practising Python concepts independently.

## 📁 Project Structure

```text
QuestionValidator/
│
├── main.py
├── models.py
├── loader.py
├── questions.json
│
├── experiments/
│   └── cli_test.py
│
├── tests/
│   └── test_validator.py
│
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

### Module Responsibilities

- **main.py:** Handles command-line arguments, coordinates application functions, displays validation errors, and generates the summary.
- **models.py:** Defines the Pydantic `Question` model and its validation constraints.
- **loader.py:** Handles JSON loading, top-level structure validation, question validation, and filtering.
- **tests/test_validator.py:** Contains automated pytest test cases.
- **experiments/:** Contains independent Python experiments.

## 🛠️ Requirements

- Python 3.14+
- [uv](https://docs.astral.sh/uv/)
- Pydantic
- pytest
- Ruff

## 🚀 Setup

### 1. Clone the Repository

```bash
git clone https://github.com/PiyushMishra2006/Question_Validator.git QuestionValidator
```

### 2. Navigate to the Project Directory

```bash
cd QuestionValidator
```

### 3. Sync the Project Environment

```bash
uv sync
```

This installs the project dependencies, including Pydantic and the development dependencies pytest and Ruff, using the dependency information in `pyproject.toml` and `uv.lock`.

## ▶️ Run the Project

Execute the following command:

```bash
uv run main.py questions.json
```

Replace `questions.json` with the path to your desired JSON file.

### Command-Line Arguments

The project uses Python's `argparse` module to support command-line arguments.

| Argument | Description | Required |
| --- | --- | --- |
| `file` | Path to the JSON input file | Yes |
| `--subject` | Filter questions by subject | No |
| `--year` | Filter questions by year | No |
| `--help` | Display command usage and available options | No |

### Examples

**1. Validate all questions**

```bash
uv run main.py questions.json
```

**2. Filter by subject**

```bash
uv run main.py questions.json --subject NLP
```

**3. Filter by year**

```bash
uv run main.py questions.json --year 2025
```

**4. Filter by both subject and year**

```bash
uv run main.py questions.json --subject NLP --year 2025
```

**5. Display command-line help**

```bash
uv run main.py --help
```

The subject and year filters are optional and can be used independently or together. When both are provided, questions must satisfy both conditions.

## 🧪 Run Tests

Run the automated test suite using pytest:

```bash
uv run python -m pytest -v
```

The test suite currently contains **16 tests** covering:

- Valid question validation.
- Missing required fields.
- Invalid data types.
- Empty question text.
- Non-dictionary input.
- Missing JSON files using pytest's `tmp_path` fixture.
- Malformed JSON using pytest's `tmp_path` fixture.
- JSON containing a non-list top-level structure.
- JSON lists containing non-dictionary elements.
- Invalid dictionaries with multiple missing fields.
- Rejection of string values where integers are expected.
- Filtering questions by subject.
- Filtering questions by subject and year.
- Validation of multiple valid questions.
- Validation of mixed valid and invalid questions, including original question indices.

## 🛠️ Code Quality

This project uses Ruff for linting and formatting Python code.

### Check Code Quality

```bash
uv run ruff check .
```

### Automatically Fix Supported Linting Issues

```bash
uv run ruff check . --fix
```

### Format Python Files

```bash
uv run ruff format .
```

### Verify Formatting

```bash
uv run ruff format --check .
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

- The top-level JSON structure must be a list.
- All required fields must be present.
- Each field must have the correct data type.
- Strict validation prevents automatic type conversion (for example, `"2024"` is rejected when an integer is expected).
- Question text is stripped of leading and trailing whitespace.
- Question text must not be empty or contain only whitespace characters.
- Invalid questions generate structured, field-specific validation errors through Pydantic.
- Invalid question reports retain the original question indices.
- Non-dictionary elements within the question list are handled by Pydantic validation.

## 🔎 Filtering Logic

The `filter_questions()` function supports filtering validated question objects using optional criteria.

- **Subject filtering:** Returns questions matching the specified subject.
- **Year filtering:** Returns questions matching the specified year.
- **Combined filtering:** Returns questions satisfying both conditions.
- **No filters:** Returns all valid questions.

## ⚠️ Error Handling

The application handles common input-related errors:

- `FileNotFoundError`: Displays a clear message when the specified file does not exist.
- `JSONDecodeError`: Reports the line and column where malformed JSON was detected.
- `ValueError`: Raised when the JSON document does not contain a list at the top level.

Handled file and JSON parsing errors result in a non-zero exit status (`1`), making the CLI easier to use in automated workflows.

## 🧩 Experiments

The `experiments/` directory contains standalone scripts used to practise Python concepts without modifying the main application.

- `cli_test.py`: A separate experiment for understanding command-line argument handling using `argparse`.

These scripts are kept separate from the main application and its automated tests.

## 💡 Concepts Demonstrated

This project demonstrates fundamental Python programming and validation concepts:

- Python functions, dictionaries, and data structures.
- JSON parsing and file handling.
- Object-oriented programming.
- Pydantic models and schema-based validation.
- Strict type checking and field constraints.
- Exception handling and exception propagation.
- Separation of concerns and modular programming.
- Command-line interface development using `argparse`.
- List comprehensions and filtering.
- Automated testing with pytest.
- Pytest fixtures and temporary file handling.
- Python linting and formatting with Ruff.
- Python project and environment management with `uv`.
- Git and GitHub version control.

## 🔮 Future Improvements

- Add support for more advanced validation rules.
- Generate detailed validation reports.
- Support multiple input files.
- Export validation results to JSON or CSV.
- Add more comprehensive filtering options.

## 👨‍💻 Author

Developed as a Python learning project.

If you find this project useful, feel free to explore, modify, and improve it!