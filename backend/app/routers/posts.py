from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.post import Post
from app.dependencies import get_current_user

router = APIRouter(prefix="/posts", tags=["Posts"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_post(content: str, user_id: int = Depends(get_current_user), db: Session = Depends(get_db)):
    new_post = Post(user_id=user_id, content=content)
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post

@router.get("/")
def list_posts(db: Session = Depends(get_db)):
    return db.query(Post).all()

# to get specific users post