from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import ai_service, crud, schemas
from ..database import get_db

router = APIRouter(prefix="/stories", tags=["stories"])


@router.post("", response_model=schemas.StepResponse, status_code=201)
def create_story(payload: schemas.StoryCreate, db: Session = Depends(get_db)):
    segment = ai_service.generate_segment(theme=payload.theme)
    story = crud.create_story(db, title=segment.title, theme=payload.theme)
    step = crud.add_step(
        db,
        story=story,
        step_number=1,
        user_choice=None,
        story_text=segment.story_text,
        choice_a=segment.choice_a,
        choice_b=segment.choice_b,
    )
    db.commit()
    db.refresh(step)
    return schemas.StepResponse(story_id=story.id, title=story.title, step=schemas.StepOut.model_validate(step))


@router.get("", response_model=list[schemas.StoryOut])
def list_stories(db: Session = Depends(get_db)):
    return crud.list_stories(db)


@router.get("/{story_id}", response_model=schemas.StoryDetail)
def get_story(story_id: int, db: Session = Depends(get_db)):
    story = crud.get_story(db, story_id)
    if not story:
        raise HTTPException(404, "Story not found")
    return story


@router.post("/{story_id}/continue", response_model=schemas.StepResponse)
def continue_story(story_id: int, payload: schemas.ContinueRequest, db: Session = Depends(get_db)):
    story = crud.get_story(db, story_id)
    if not story:
        raise HTTPException(404, "Story not found")
    if not story.steps:
        raise HTTPException(400, "Story has no steps yet")

    history = [
        {
            "story_text": s.story_text,
            "choice_a": s.choice_a,
            "choice_b": s.choice_b,
        }
        for s in story.steps
    ]
    segment = ai_service.generate_segment(
        theme=story.theme,
        title=story.title,
        history=history,
        selected_choice=payload.selected_choice,
    )
    next_number = story.steps[-1].step_number + 1
    step = crud.add_step(
        db,
        story=story,
        step_number=next_number,
        user_choice=payload.selected_choice,
        story_text=segment.story_text,
        choice_a=segment.choice_a,
        choice_b=segment.choice_b,
    )
    db.commit()
    db.refresh(step)
    return schemas.StepResponse(story_id=story.id, title=story.title, step=schemas.StepOut.model_validate(step))
