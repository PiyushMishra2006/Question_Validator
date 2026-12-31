import unittest
import json
from main import load_questions,Question,filter_questions
from pydantic import ValidationError

class TestValidator(unittest.TestCase):

    def test_missing_field(self):
        question = {
                "subject": "Physics",
                "year": 2025,
                "text": "Explain Newton's Laws"
            }
        with self.assertRaises(ValidationError) as e:
            Question.model_validate(question)
        errors = e.exception.errors()
        self.assertIn("marks",errors[0]["loc"])

        
    def test_invalid_data_types(self):
        question = {
            "subject": "Physics",
            "year": "2025",
            "marks": 10,
            "text": "Explain Newton's Laws"
        }  
        with self.assertRaises(ValidationError) as e:
            Question.model_validate(question)
        errors = e.exception.errors()
        self.assertIn("year",errors[0]["loc"])

    def test_empty_text(self):
        question = {
                "subject": "Physics",
                "year": 2025,
                "marks": 10,
                "text": ""
        }
        with self.assertRaises(ValidationError) as e:
            Question.model_validate(question)
        errors = e.exception.errors()
        self.assertIn("text",errors[0]["loc"])

    def test_non_dict_obj(self):
        question = "Explain Newton's Law"
        with self.assertRaises(ValidationError) as e:
            Question.model_validate(question)
        errors = e.exception.errors()
        self.assertEqual(errors[0]["type"], "model_type")

    def test_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            load_questions("missing.json")

    def test_invalid_json(self):
        with self.assertRaises(json.JSONDecodeError):
            load_questions("invalid.json")  

    def test_valid_question(self):
        data = {
            "subject": "Physics",
            "year": 2025,
            "marks": 10,
            "text": "Explain Newton's Laws"
        }
        question = Question.model_validate(data)
        self.assertIsInstance(question,Question)

    def test_invalid_dictionary(self):
        data = {"Hello":"Hi"}
        with self.assertRaises(ValidationError) as e:
            Question.model_validate(data)
        errors = e.exception.errors()
        missing_fields = [error["loc"][0] for error in errors]
        self.assertCountEqual(
            missing_fields,
            ["subject", "year", "marks", "text"]
        )

    def test_year_string_rejected(self):
        question = {
            "subject": "Python",
            "year": "2024",
            "marks": 10,
            "text": "Explain Multilevel Inheritance"
        }
        with self.assertRaises(ValidationError):
            Question.model_validate(question)

    def test_filter_by_subject(self):
        questions = [
        Question(subject="Physics", year=2025, marks=10, text="Newton's Laws"),
        Question(subject="NLP", year=2025, marks=5, text="Explain Tokenization"),
        Question(subject="Physics", year=2024, marks=10, text="Explain Motion")
        ]

        result = filter_questions(questions, subject="Physics")

        self.assertEqual(len(result), 2)
        self.assertTrue(all(q.subject == "Physics" for q in result))

    def test_filter_by_both(self):
        questions = [
            Question(subject="Physics", year=2025, marks=10, text="Newton's Laws"),
            Question(subject="NLP", year=2025, marks=5, text="Explain Tokenization"),
            Question(subject="Physics", year=2024, marks=10, text="Explain Motion")
        ]
        result = filter_questions(questions,subject="Physics",year=2025)
        self.assertEqual(len(result),1)
        self.assertTrue(all(q.subject == "Physics" and q.year == 2025 for q in result))
        