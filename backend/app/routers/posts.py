from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional

from app.database import get_db
from app.models.post import Post
from app.models.user import User
from app.models.like import Like
from app.models.comment import Comment
from app.dependencies import get_current_user, get_optional_user
from app.schemas.post import PostCreate, PostUpdate, Post as PostSchema

router = APIRouter(prefix="/posts", tags=["Posts"])

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_post(
    post_data: PostCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new post"""
    new_post = Post(
        user_id=current_user.user_id,
        text=post_data.text,
        media=post_data.media
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    
    # Return post with user info
    return {
        "post_id": new_post.post_id,
        "user_id": new_post.user_id,
        "username": current_user.username,
        "text": new_post.text,
        "media": new_post.media,
        "created_at": new_post.created_at,
        "likes_count": 0,
        "comments_count": 0,
        "is_liked": False
    }

@router.get("/", response_model=List[dict])
def list_posts(
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    """Get all posts with like/comment counts and user info"""
    posts = db.query(Post).order_by(Post.created_at.desc()).all()
    
    result = []
    for post in posts:
        # Get like count
        likes_count = db.query(func.count(Like.like_id)).filter(
            Like.post_id == post.post_id
        ).scalar() or 0
        
        # Get comment count
        comments_count = db.query(func.count(Comment.comment_id)).filter(
            Comment.post_id == post.post_id
        ).scalar() or 0
        
        # Check if current user liked this post
        is_liked = False
        if current_user:
            like = db.query(Like).filter(
                Like.post_id == post.post_id,
                Like.user_id == current_user.user_id
            ).first()
            is_liked = like is not None
        
        result.append({
            "post_id": post.post_id,
            "user_id": post.user_id,
            "username": post.user.username,
            "text": post.text,
            "media": post.media,
            "created_at": post.created_at,
            "likes_count": likes_count,
            "comments_count": comments_count,
            "is_liked": is_liked
        })
    
    return result

@router.get("/{post_id}")
def get_post(
    post_id: int,
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    """Get a specific post by ID"""
    post = db.query(Post).filter(Post.post_id == post_id).first()
    
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    
    # Get like count
    likes_count = db.query(func.count(Like.like_id)).filter(
        Like.post_id == post.post_id
    ).scalar() or 0
    
    # Get comment count
    comments_count = db.query(func.count(Comment.comment_id)).filter(
        Comment.post_id == post.post_id
    ).scalar() or 0
    
    # Check if current user liked this post
    is_liked = False
    if current_user:
        like = db.query(Like).filter(
            Like.post_id == post.post_id,
            Like.user_id == current_user.user_id
        ).first()
        is_liked = like is not None
    
    return {
        "post_id": post.post_id,
        "user_id": post.user_id,
        "username": post.user.username,
        "text": post.text,
        "media": post.media,
        "created_at": post.created_at,
        "likes_count": likes_count,
        "comments_count": comments_count,
        "is_liked": is_liked
    }

@router.get("/user/{user_id}", response_model=List[dict])
def get_user_posts(
    user_id: int,
    current_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db)
):
    """Get all posts by a specific user"""
    posts = db.query(Post).filter(
        Post.user_id == user_id
    ).order_by(Post.created_at.desc()).all()
    
    result = []
    for post in posts:
        # Get like count
        likes_count = db.query(func.count(Like.like_id)).filter(
            Like.post_id == post.post_id
        ).scalar() or 0
        
        # Get comment count
        comments_count = db.query(func.count(Comment.comment_id)).filter(
            Comment.post_id == post.post_id
        ).scalar() or 0
        
        # Check if current user liked this post
        is_liked = False
        if current_user:
            like = db.query(Like).filter(
                Like.post_id == post.post_id,
                Like.user_id == current_user.user_id
            ).first()
            is_liked = like is not None
        
        result.append({
            "post_id": post.post_id,
            "user_id": post.user_id,
            "username": post.user.username,
            "text": post.text,
            "media": post.media,
            "created_at": post.created_at,
            "likes_count": likes_count,
            "comments_count": comments_count,
            "is_liked": is_liked
        })
    
    return result

@router.put("/{post_id}")
def update_post(
    post_id: int,
    post_data: PostUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a post (only owner or admin can update)"""
    post = db.query(Post).filter(Post.post_id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    # Owner or admin check
    if post.user_id != current_user.user_id and not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this post"
        )

    if post_data.text is not None:
        post.text = post_data.text

    if post_data.media is not None:
        post.media = post_data.media

    db.commit()
    db.refresh(post)
    
    # Get updated counts
    likes_count = db.query(func.count(Like.like_id)).filter(
        Like.post_id == post.post_id
    ).scalar() or 0
    
    comments_count = db.query(func.count(Comment.comment_id)).filter(
        Comment.post_id == post.post_id
    ).scalar() or 0
    
    is_liked = False
    like = db.query(Like).filter(
        Like.post_id == post.post_id,
        Like.user_id == current_user.user_id
    ).first()
    is_liked = like is not None
    
    return {
        "post_id": post.post_id,
        "user_id": post.user_id,
        "username": post.user.username,
        "text": post.text,
        "media": post.media,
        "created_at": post.created_at,
        "likes_count": likes_count,
        "comments_count": comments_count,
        "is_liked": is_liked
    }

@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(
    post_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a post (only owner or admin can delete)"""
    post = db.query(Post).filter(Post.post_id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    # Owner or admin check
    if post.user_id != current_user.user_id and not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this post"
        )

    db.delete(post)
    db.commit()
    return None
