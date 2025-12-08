from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.like import Like
from app.models.post import Post
from app.models.user import User
from app.dependencies import get_current_user

router = APIRouter(prefix="/likes", tags=["Likes"])


#  LIKE A POST 
@router.post("/{post_id}", status_code=status.HTTP_201_CREATED)
def like_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Check if post exists
    post = db.query(Post).filter(Post.post_id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    # Check if user already liked this post
    existing_like = db.query(Like).filter(
        Like.post_id == post_id,
        Like.user_id == current_user.user_id
    ).first()

    if existing_like:
        raise HTTPException(status_code=400, detail="You have already liked this post")

    like = Like(post_id=post_id, user_id=current_user.user_id)
    db.add(like)
    db.commit()
    db.refresh(like)
    return {"message": "Post liked", "like": like}


# UNLIKE A POST
@router.delete("/{post_id}", status_code=status.HTTP_200_OK)
def unlike_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    like = db.query(Like).filter(
        Like.post_id == post_id,
        Like.user_id == current_user.user_id
    ).first()

    if not like:
        raise HTTPException(status_code=404, detail="Like not found")

    db.delete(like)
    db.commit()
    return {"message": "Like removed"}


# GET LIKES FOR A POST 
@router.get("/{post_id}", status_code=status.HTTP_200_OK)
def get_likes(
    post_id: int,
    db: Session = Depends(get_db)
):
    likes = db.query(Like).filter(Like.post_id == post_id).all()
    return {"total_likes": len(likes), "likes": likes}
