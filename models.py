from typing import Annotated

from pydantic import BaseModel, ConfigDict, StringConstraints


class Question(BaseModel):
    model_config = ConfigDict(strict=True)
    subject: str
    year: int
    marks: int
    text: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
