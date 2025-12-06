from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.hashtag import Hashtag
from app.models.post_hashtag import PostHashtag
from app.models.post import Post

router = APIRouter(prefix="/hashtags", tags=["Hashtags"])

@router.post("/create")
def create_hashtag(tag_name: str, db: Session = Depends(get_db)):
    """Create a new hashtag."""

    existing = db.query(Hashtag).filter(Hashtag.tag_name == tag_name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Hashtag already exists.")

    hashtag = Hashtag(tag_name=tag_name)
    db.add(hashtag)
    db.commit()
    db.refresh(hashtag)

    return {"message": "Hashtag created", "hashtag": hashtag}

@router.get("/")
def list_hashtags(db: Session = Depends(get_db)):
    """List all hashtags."""
    
    tags = db.query(Hashtag).all()
    return {"total": len(tags), "hashtags": tags}

@router.get("/posts/{tag_name}")
def get_posts_by_hashtag(tag_name: str, db: Session = Depends(get_db)):
    """Get all posts that contain a given hashtag."""

    hashtag = db.query(Hashtag).filter(Hashtag.tag_name == tag_name).first()

    if not hashtag:
        raise HTTPException(status_code=404, detail="Hashtag not found.")

    post_links = db.query(PostHashtag).filter(
        PostHashtag.tag_id == hashtag.tag_id
    ).all()

    # Get actual posts
    posts = [
        db.query(Post).filter(Post.post_id == link.post_id).first()
        for link in post_links
    ]

    return {"tag": tag_name, "total_posts": len(posts), "posts": posts}
