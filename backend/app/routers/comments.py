from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.comment import Comment
from app.models.post import Post
from app.routers.auth import get_current_user
router = APIRouter(prefix="/comments", tags=["Comments"])

def get_db():
    db = SessionLocal()
    try: 
        yield db
    finally:  
        db.close()

# Creating comment
@router.posts("/")
def create_comment(
    post_id: int,
    text: str,
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):
     # Check if post exists
    post_exists = db.query(Post).filter(Post.post_id == post_id).first()
    if not post_exists:
        raise HTTPException(status_code=404, detail="Post not found")

    new_comment = Comment(
        post_id=post_id,
        user_id=user_id,
        text=text
    )

    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)

    return new_comment

@router.get("/{post_id}")
def get_comments(post_id: int, db: Session = Depends(get_db)):
    comments = db.query(Comment).filter(Comment.post_id == post_id).all()
    return comments

# Delete a Comment

@router.delete("/{comment_id}")
def delete_comment(
    comment_id: int,
    user_id: int = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    comment = db.query(Comment).filter(Comment.comment_id == comment_id).first()

    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")

    if comment.user_id != user_id:
        raise HTTPException(
            status_code=403,
            detail="You are not allowed to delete this comment"
        )

    db.delete(comment)
    db.commit()

    return {"message": "Comment deleted successfully"}
