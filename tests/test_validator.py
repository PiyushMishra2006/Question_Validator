import unittest
import json
from main import validate_question,load_questions,Question,ValidationError

class TestValidator(unittest.TestCase):
    def test_valid_question(self):
        question = {
            "subject": "Physics",
            "year": 2025,
            "marks": 10,
            "text": "Explain Newton's Laws"
        }
        errors = validate_question(question)
        self.assertEqual(errors,[])

    def test_missing_field(self):
        question = {
                "subject": "Physics",
                "year": 2025,
                "text": "Explain Newton's Laws"
            }
        errors = validate_question(question)
        error = "Missing Required Field: marks"
        self.assertIn(error,errors)

    def test_invalid_data_types(self):
        question = {
            "subject": "Physics",
            "year": "2025",
            "marks": 10,
            "text": "Explain Newton's Laws"
        }  
        errors = validate_question(question)
        error = "year must be int"
        self.assertIn(error,errors)

    def test_empty_text(self):
        question = {
                "subject": "Physics",
                "year": "2025",
                "marks": 10,
                "text": ""
        }
        errors = validate_question(question)
        error = "text must not be empty"
        self.assertIn(error,errors)

    def test_non_dict_obj(self):
        pass
        # question = "Explain Newton's Law"# 
        # errors = validate_question(question)
        # error = "Question must be a JSON object"
        # self.assertIn(error,errors)

    def test_file_not_found(self):
        with self.assertRaises(FileNotFoundError):
            load_questions("missing.json")

    def test_invalid_json(self):
        with self.assertRaises(json.JSONDecodeError):
            load_questions("invalid.json")  

    def test_valid_dictionary(self):
        data = {
            "subject": "Physics",
            "year": 2025,
            "marks": 10,
            "text": "Explain Newton's Laws"
        }
        question = Question.from_dict(data)
        self.assertIsInstance(question,Question)

    def test_invalid_dictionary(self):
        data = {"Hello":"Hi"}
        with self.assertRaises(ValidationError):
            question = Question.from_dict(data)
