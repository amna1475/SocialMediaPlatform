from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.comment import Comment
from app.models.post import Post
from app.models.user import User
from app.dependencies import get_current_user

router = APIRouter(prefix="/comments", tags=["Comments"])

# Creating comment
@router.post("/create")
def create_comment(
    post_id: int,
    text: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
     # Check if post exists
    post_exists = db.query(Post).filter(Post.post_id == post_id).first()
    if not post_exists:
        raise HTTPException(status_code=404, detail="Post not found")

    new_comment = Comment(
        post_id=post_id,
        user_id=current_user.user_id,
        text=text
    )

    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)

    return {
        "comment_id": new_comment.comment_id,
        "post_id": new_comment.post_id,
        "user_id": new_comment.user_id,
        "username": current_user.username,
        "text": new_comment.text,
        "created_at": new_comment.created_at
    }

@router.get("/{post_id}")
def get_comments(post_id: int, db: Session = Depends(get_db)):
    comments = db.query(Comment).filter(Comment.post_id == post_id).order_by(Comment.created_at.desc()).all()
    return [
        {
            "comment_id": c.comment_id,
            "post_id": c.post_id,
            "user_id": c.user_id,
            "username": c.user.username,
            "text": c.text,
            "created_at": c.created_at
        }
        for c in comments
    ]

# Delete a Comment
@router.delete("/{comment_id}")
def delete_comment(
    comment_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    comment = db.query(Comment).filter(Comment.comment_id == comment_id).first()

    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")

    # Owner or admin can delete
    if comment.user_id != current_user.user_id and not current_user.is_admin:
        raise HTTPException(
            status_code=403,
            detail="You are not allowed to delete this comment"
        )

    db.delete(comment)
    db.commit()

    return {"message": "Comment deleted successfully"}
