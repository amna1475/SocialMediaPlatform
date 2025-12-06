from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app.database import get_db
from app.models.story import Story
from app.models.user import User
from app.routers.auth import get_current_user

router = APIRouter(prefix="/stories", tags=["Stories"])

@router.post("/create")
def create_story(
    media: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new story (valid for 24 hours)."""

    expiration_time = datetime.utcnow() + timedelta(hours=24)

    story = Story(
        user_id=current_user.user_id,
        media=media,
        expiration_time=expiration_time
    )

    db.add(story)
    db.commit()
    db.refresh(story)

    return {"message": "Story created", "story": story}

@router.get("/active")
def get_active_stories(db: Session = Depends(get_db)):
    """Get all active (non-expired) stories."""

    now = datetime.utcnow()

    stories = db.query(Story).filter(
        Story.expiration_time > now
    ).order_by(Story.created_at.desc()).all()

    return {"total": len(stories), "stories": stories}

@router.get("/user/{user_id}")
def get_user_stories(user_id: int, db: Session = Depends(get_db)):
    """Get active stories of a specific user."""

    now = datetime.utcnow()

    stories = db.query(Story).filter(
        Story.user_id == user_id,
        Story.expiration_time > now
    ).order_by(Story.created_at.desc()).all()

    return {"total": len(stories), "stories": stories}
