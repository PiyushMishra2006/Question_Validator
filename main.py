import json
from dataclasses import dataclass

class ValidationError(Exception):
    pass

@dataclass
class Question:
    subject:str
    year:int
    marks:int
    text:str
    @classmethod
    def from_dict(cls,data:dict)-> "Question" :
        errors = validate_question(data)
        if  errors:
            raise ValidationError(errors)
        return cls(
                data["subject"],
                data["year"],
                data["marks"],
                data["text"]
        )


def load_questions(path:str)-> list[dict]:
    try:
        with open(path, 'r',encoding="UTF-8") as f:
            questions = json.load(f)
            return questions
    except FileNotFoundError as e:
        print(e)
        raise
    except json.JSONDecodeError as e:
        print(f"Error: {e} at {e.lineno},{e.colno}")
        raise


def validate_question(question: dict) -> list[str]:
    if not isinstance(question,dict):
        return ["Question must be a JSON object"]
    errors = []
    required_fields = ['subject','year','marks','text']
    # Key Existence Check
    for key in required_fields:
        if key not in question:
            errors.append(f"Missing Required Field: {key}")
    # Value Type check
    expected_types = {
        "subject":str,
        "year":int,
        "marks":int,
        "text":str
    }
    for field , expected_type in expected_types.items():
        if field in question:
            if not type(question[field]) is expected_type:
                errors.append(f"{field} must be {expected_type.__name__}")
    if "text" in question and type(question["text"]) is str:
        if not question["text"].strip():
            errors.append("text must not be empty")
    return errors

def main():
    
    questions = load_questions('questions.json')
    valid_questions = []
    invalid_count = 0

    for index,question in enumerate(questions,start=1):
        try:
            valid_questions.append(Question.from_dict(question))
        except ValidationError as e:
            invalid_count += 1
            print(f"Question no. {index}:")
            for error in e.args[0]:
                print("-",error)
    
    print("**** SUMMARY ****")
    print("Total Number of questions: ",len(questions))
    print("Valid Questions: ",len(valid_questions))
    print("Invalid Questions: ",invalid_count)

if __name__ == "__main__" :
    main()