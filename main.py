import json
from typing import Annotated
import argparse
from pydantic import BaseModel,ConfigDict,ValidationError,StringConstraints

class Question(BaseModel):
    model_config = ConfigDict(strict=True)
    subject : str
    year : int
    marks : int
    text: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]

def load_questions(path:str)-> list[dict]:
    with open(path, 'r',encoding="UTF-8") as f:
        questions = json.load(f)
        return questions

def filter_questions(
        questions: list[Question],
        subject: str|None = None,
        year: int|None = None
)-> list[Question]:
    filtered_questions = questions
    if  subject is not None:
        filtered_questions = [question for question in filtered_questions if question.subject == subject]
    if  year is not None :
        filtered_questions = [question for question in filtered_questions if question.year == year]
    return filtered_questions

def main():

    parser = argparse.ArgumentParser(
    description="Validate exam questions stored in a JSON file."
    )

    parser.add_argument("file", help="Path to the JSON file")
    parser.add_argument("--subject", help="Filter questions by subject")
    parser.add_argument("--year", type=int, help="Filter questions by year")
    args = parser.parse_args()

    try:
        questions = load_questions(args.file)
    except FileNotFoundError as e:
        parser.exit(1,message=f"Error: File {args.file} not found.")
    except json.JSONDecodeError as e:
        parser.exit(1,message=f"Error: Invalid JSON at line  {e.lineno} column {e.colno} ")
    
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

    filtered_questions = filter_questions(valid_questions,args.subject,args.year)

    print("Filtered Questions:", len(filtered_questions))
    for question in filtered_questions:
        print(question)

    print(f"{'='*10} SUMMARY {'='*10}")
    print("Total Number of questions: ",len(questions))
    print("Valid Questions: ",len(valid_questions))
    print("Invalid Questions: ",invalid_count)

if __name__ == "__main__" :
    main()