from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from app.database import get_db
from app.routers.auth import get_current_user
from app.models.user import User
from app.models.post import Post
from app.models.like import Like
from app.models.comment import Comment
from app.models.follow import Follow
from app.models.message import Message

router = APIRouter()

@router.get("/user-stats")
def get_user_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get statistics for the current user."""
    post_count = db.query(func.count(Post.post_id)).filter(
        Post.user_id == current_user.user_id
    ).scalar() or 0
    
    follower_count = db.query(func.count(Follow.follow_id)).filter(
        Follow.followee_id == current_user.user_id
    ).scalar() or 0
    
    following_count = db.query(func.count(Follow.follow_id)).filter(
        Follow.follower_id == current_user.user_id
    ).scalar() or 0
    
    total_likes = db.query(func.count(Like.like_id)).join(
        Post, Like.post_id == Post.post_id
    ).filter(Post.user_id == current_user.user_id).scalar() or 0
    
    total_comments = db.query(func.count(Comment.comment_id)).join(
        Post, Comment.post_id == Post.post_id
    ).filter(Post.user_id == current_user.user_id).scalar() or 0
    
    return {
        "post_count": post_count,
        "follower_count": follower_count,
        "following_count": following_count,
        "total_likes": total_likes,
        "total_comments": total_comments
    }

@router.get("/popular-posts")
def get_popular_posts(limit: int = 10, db: Session = Depends(get_db)):
    """Get most popular posts (by like count)."""
    popular = db.query(
        Post.post_id,
        Post.text,
        Post.user_id,
        func.count(Like.like_id).label("like_count")
    ).outerjoin(
        Like, Post.post_id == Like.post_id
    ).group_by(
        Post.post_id, Post.text, Post.user_id
    ).order_by(
        func.count(Like.like_id).desc()
    ).limit(limit).all()
    
    return [
        {
            "post_id": row.post_id,
            "text": row.text,
            "user_id": row.user_id,
            "like_count": row.like_count
        }
        for row in popular
    ]

@router.get("/engagement-rate")
def get_engagement_rate(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Calculate engagement rate for current user's posts."""
    post_count = db.query(func.count(Post.post_id)).filter(
        Post.user_id == current_user.user_id
    ).scalar() or 0
    
    if post_count == 0:
        return {"engagement_rate": 0, "post_count": 0}
    
    total_likes = db.query(func.count(Like.like_id)).join(
        Post, Like.post_id == Post.post_id
    ).filter(Post.user_id == current_user.user_id).scalar() or 0
    
    total_comments = db.query(func.count(Comment.comment_id)).join(
        Post, Comment.post_id == Post.post_id
    ).filter(Post.user_id == current_user.user_id).scalar() or 0
    
    total_engagement = total_likes + total_comments
    engagement_rate = (total_engagement / post_count) if post_count > 0 else 0
    
    return {
        "engagement_rate": round(engagement_rate, 2),
        "post_count": post_count,
        "total_likes": total_likes,
        "total_comments": total_comments,
        "total_engagement": total_engagement
    }

@router.get("/activity-timeline")
def get_activity_timeline(
    days: int = 7,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get activity timeline for the current user."""
    from datetime import datetime, timedelta
    
    start_date = datetime.utcnow() - timedelta(days=days)
    
    posts = db.query(
        func.date(Post.created_at).label("date"),
        func.count(Post.post_id).label("count")
    ).filter(
        Post.user_id == current_user.user_id,
        Post.created_at >= start_date
    ).group_by(
        func.date(Post.created_at)
    ).all()
    
    return [
        {
            "date": str(row.date),
            "post_count": row.count
        }
        for row in posts
    ]

