from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class StoryCreate(BaseModel):
    theme: str = Field(min_length=1, max_length=120)


class ContinueRequest(BaseModel):
    selected_choice: Literal["a", "b"]


class StepOut(BaseModel):
    id: int
    step_number: int
    user_choice: str | None
    story_text: str
    choice_a: str
    choice_b: str
    created_at: datetime

    class Config:
        from_attributes = True


class StoryOut(BaseModel):
    id: int
    title: str
    theme: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class StoryDetail(StoryOut):
    steps: list[StepOut]


class StepResponse(BaseModel):
    story_id: int
    title: str
    step: StepOut


class AISegment(BaseModel):
    title: str
    story_text: str
    choice_a: str
    choice_b: str
