import json
from typing import Annotated

from pydantic import BaseModel,ConfigDict,ValidationError,StringConstraints

class Question(BaseModel):
    model_config = ConfigDict(strict=True)
    subject : str
    year : int
    marks : int
    text: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]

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

def main():
    
    questions = load_questions('questions.json')
    valid_questions = []
    invalid_count = 0

    for index,question in enumerate(questions,start=1):
        try:
            valid_questions.append(Question.model_validate(question))
        except ValidationError as e:
            invalid_count += 1
            print(f"Question no. {index}:")
            for error in e.errors():
                field = error["loc"][0]
                message = error["msg"]
                print(f"{field}: {message}")
    
    print(f"{'='*10} SUMMARY {'='*10}")
    print("Total Number of questions: ",len(questions))
    print("Valid Questions: ",len(valid_questions))
    print("Invalid Questions: ",invalid_count)

if __name__ == "__main__" :
    main()