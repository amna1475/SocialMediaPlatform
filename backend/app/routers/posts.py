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
from fastapi import HTTPException

@router.put("/{post_id}")
def update_post(
    post_id: int,
    content: str = None,
    media_urls: list[str] = None,
    db: Session = Depends(get_db),
    current_user: int = Depends(get_current_user)
):
    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    # owner or admin check
    if post.user_id != current_user.id and not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not authorized to update this post")

    if content is not None:
        post.content = content

    if media_urls is not None:
        post.media_urls = media_urls  # ensure column is JSON or ARRAY

    db.commit()
    db.refresh(post)
    return post

# delete post
@router.delete("/{post_id}", status_code=204)
def delete_post(
    post_id: int,
    db: Session = Depends(get_db),
    current_user: int = Depends(get_current_user)
):
    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    if post.user_id != current_user.id and not current_user.is_admin:
        raise HTTPException(status_code=403, detail="Not authorized to delete this post")

    db.delete(post)
    db.commit()
    return

@router.get("/hashtag/{tag}")
def search_by_hashtag(
    tag: str,
    page: int = 1,
    per_page: int = 20,
    db: Session = Depends(get_db)
):
    posts = (
        db.query(Post)
        .filter(Post.hashtags.contains([tag]))     # Postgres ARRAY or JSON
        .order_by(Post.created_at.desc())
        .offset((page - 1) * per_page)
        .limit(per_page)
        .all()
    )

    return {
        "items": posts,
        "page": page,
        "per_page": per_page,
        "total": len(posts)
    }
