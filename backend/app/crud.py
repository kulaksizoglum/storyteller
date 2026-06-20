from sqlalchemy.orm import Session

from . import models


def create_story(db: Session, *, title: str, theme: str) -> models.Story:
    story = models.Story(title=title, theme=theme)
    db.add(story)
    db.flush()
    return story


def add_step(
    db: Session,
    *,
    story: models.Story,
    step_number: int,
    user_choice: str | None,
    story_text: str,
    choice_a: str,
    choice_b: str,
) -> models.StoryStep:
    step = models.StoryStep(
        story_id=story.id,
        step_number=step_number,
        user_choice=user_choice,
        story_text=story_text,
        choice_a=choice_a,
        choice_b=choice_b,
    )
    db.add(step)
    return step


def list_stories(db: Session) -> list[models.Story]:
    return db.query(models.Story).order_by(models.Story.updated_at.desc()).all()


def get_story(db: Session, story_id: int) -> models.Story | None:
    return db.get(models.Story, story_id)
