import json

import pytest
from pydantic import ValidationError

from loader import filter_questions, load_questions, validate_questions
from models import Question


def test_missing_field():
    question = {"subject": "Physics", "year": 2025, "text": "Explain Newton's Laws"}
    with pytest.raises(ValidationError) as e:
        Question.model_validate(question)
    errors = e.value.errors()
    assert "marks" in errors[0]["loc"]


def test_invalid_data_types():
    question = {
        "subject": "Physics",
        "year": "2025",
        "marks": 10,
        "text": "Explain Newton's Laws",
    }
    with pytest.raises(ValidationError) as e:
        Question.model_validate(question)
    errors = e.value.errors()
    assert "year" in errors[0]["loc"]


def test_empty_text():
    question = {"subject": "Physics", "year": 2025, "marks": 10, "text": ""}
    with pytest.raises(ValidationError) as e:
        Question.model_validate(question)
    errors = e.value.errors()
    assert "text" in errors[0]["loc"]


def test_non_dict_obj():
    question = "Explain Newton's Law"
    with pytest.raises(ValidationError) as e:
        Question.model_validate(question)
    errors = e.value.errors()
    assert errors[0]["type"] == "model_type"


def test_file_not_found(tmp_path):
    missing_file = tmp_path / "missing.json"
    with pytest.raises(FileNotFoundError):
        load_questions(missing_file)


def test_invalid_json(tmp_path):
    invalid_file = tmp_path / "invalid.json"
    invalid_file.write_text('"{subject":"Physics",')

    with pytest.raises(json.JSONDecodeError):
        load_questions(invalid_file)


def test_valid_question():
    data = {
        "subject": "Physics",
        "year": 2025,
        "marks": 10,
        "text": "Explain Newton's Laws",
    }
    question = Question.model_validate(data)
    assert isinstance(question, Question)


def test_invalid_dictionary():
    data = {"Hello": "Hi"}
    with pytest.raises(ValidationError) as e:
        Question.model_validate(data)
    errors = e.value.errors()
    missing_fields = [error["loc"][0] for error in errors]
    assert sorted(missing_fields) == sorted(["subject", "year", "marks", "text"])


def test_year_string_rejected():
    question = {
        "subject": "Python",
        "year": "2024",
        "marks": 10,
        "text": "Explain Multilevel Inheritance",
    }
    with pytest.raises(ValidationError):
        Question.model_validate(question)


def test_filter_by_subject():
    questions = [
        Question(subject="Physics", year=2025, marks=10, text="Newton's Laws"),
        Question(subject="NLP", year=2025, marks=5, text="Explain Tokenization"),
        Question(subject="Physics", year=2024, marks=10, text="Explain Motion"),
    ]
    result = filter_questions(questions, subject="Physics")

    assert len(result) == 2
    assert all(q.subject == "Physics" for q in result)


def test_filter_by_both():
    questions = [
        Question(subject="Physics", year=2025, marks=10, text="Newton's Laws"),
        Question(subject="NLP", year=2025, marks=5, text="Explain Tokenization"),
        Question(subject="Physics", year=2024, marks=10, text="Explain Motion"),
    ]
    result = filter_questions(questions, subject="Physics", year=2025)
    assert len(result) == 1
    assert all(q.subject == "Physics" and q.year == 2025 for q in result)


def test_all_valid():
    questions = [
        {
            "subject": "NLP",
            "year": 2026,
            "marks": 10,
            "text": "Differentiate between RNN,LSTM,GRU",
        },
        {
            "subject": "C++",
            "year": 2026,
            "marks": 5,
            "text": "What is Runtime Polymorphism",
        },
        {
            "subject": "System Design",
            "year": 2024,
            "marks": 7,
            "text": "Differentiate between vertical and horizontal scaling",
        },
    ]
    valid_questions, invalid_questions = validate_questions(questions)
    assert len(valid_questions) == 3
    assert len(invalid_questions) == 0
    assert all(isinstance(q, Question) for q in valid_questions)


def test_invalid():
    questions = [
        {
            "subject": "Physics",
            "year": 2025,
            "marks": 10,
            "text": "Explain Newton's Laws",
        },
        {"subject": "NLP", "year": "2025", "marks": 5, "text": "Explain Tokenization"},
        {"subject": "Python", "year": 2024, "marks": 10, "text": "Explain OOP"},
        {"subject": "Physics", "year": 2025, "marks": 10, "text": ""},
    ]
    valid_questions, invalid_questions = validate_questions(questions)
    assert len(valid_questions) == 2
    assert len(invalid_questions) == 2
    invalid_indices = [error["index"] for error in invalid_questions]
    assert invalid_indices == [2, 4]


def test_json_not_list(tmp_path):
    file = tmp_path / "invalid_structure.json"
    file.write_text('{"subject" : "Physics"}', encoding="UTF-8")
    with pytest.raises(ValueError):
        load_questions(file)


def test_json_list_with_invalid_element(tmp_path):
    file = tmp_path / "mixed_questions.json"
    file.write_text('[{"subject": "Physics"}, "Invalid question"]', encoding="utf-8")

    questions = load_questions(file)

    assert len(questions) == 2
    assert isinstance(questions[0], dict)
    assert isinstance(questions[1], str)


def test_validate_questions_with_non_dict_element():
    questions = [
        {"subject": "Physics", "year": 2025, "marks": 10, "text": "Explain gravity."},
        "Invalid question",
    ]

    valid, invalid = validate_questions(questions)

    assert len(valid) == 1
    assert len(invalid) == 1
    assert invalid[0]["index"] == 2
