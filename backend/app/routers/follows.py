from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.follow import Follow
from app.models.user import User
from app.routers.auth import get_current_user


router = APIRouter(prefix="/follow", tags=["Follow"])

# follow another user
@router.post("/{user_id_to_follow}")
def follow_user(
    user_id_to_follow: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Follow another user."""

    # You cannot follow yourself
    if current_user.user_id == user_id_to_follow:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You cannot follow yourself."
        )

    # Check if user exists
    followee = db.query(User).filter(User.user_id == user_id_to_follow).first()
    if not followee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User to follow not found."
        )

    # Check if already following (UniqueConstraint)
    existing_follow = db.query(Follow).filter(
        Follow.follower_id == current_user.user_id,
        Follow.followee_id == user_id_to_follow
    ).first()

    if existing_follow:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You are already following this user."
        )

    # Create follow record
    follow = Follow(
        follower_id=current_user.user_id,
        followee_id=user_id_to_follow
    )
    db.add(follow)
    db.commit()
    db.refresh(follow)

    return {"message": "Followed successfully", "follow": {"id": follow.follow_id}}

@router.delete("/{user_id_to_unfollow}")
def unfollow_user(
    user_id_to_unfollow: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Unfollow a user."""

    follow_record = db.query(Follow).filter(
        Follow.follower_id == current_user.user_id,
        Follow.followee_id == user_id_to_unfollow
    ).first()

    if not follow_record:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You are not following this user."
        )

    db.delete(follow_record)
    db.commit()

    return {"message": "Unfollowed successfully"}

@router.get("/following")
def get_following(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all users that the current user is following."""

    followings = db.query(Follow).filter(
        Follow.follower_id == current_user.user_id
    ).all()

    return {
        "total": len(followings),
        "following": [
            {
                "follow_id": f.follow_id,
                "user_id": f.followee.user_id,
                "username": f.followee.username
            }
            for f in followings
        ]
    }

@router.get("/followers")
def get_followers(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all users who follow the current user."""

    followers = db.query(Follow).filter(
        Follow.followee_id == current_user.user_id
    ).all()

    return {
        "total": len(followers),
        "followers": [
            {
                "follow_id": f.follow_id,
                "user_id": f.follower.user_id,
                "username": f.follower.username
            }
            for f in followers
        ]
    }
