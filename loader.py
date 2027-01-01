import json
from models import Question
from pydantic import ValidationError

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

def validate_questions(questions: list[dict])-> tuple[list[Question],list[dict]]:
    valid_questions = []
    invalid_questions = []

    for index,question in enumerate(questions,start=1):
        try:
            valid_questions.append(Question.model_validate(question))
        except ValidationError as e:
            invalid_questions.append({
                "index": index,
                "errors": e.errors()
            })
    
    return valid_questions,invalid_questions
