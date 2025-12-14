from fastapi import APIRouter, Depends,HTTPException
from app.dependencies import get_admin_user 
from app.models.user import User
from app.models.post import Post

from app.database import get_db
from sqlalchemy.orm import Session


router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)

@router.get("/admin/data")
def get_admin_data(db: Session = Depends(get_db),current_user: User = Depends(get_admin_user)):
    return {"message": "This is admin datam for {current_user.username}"}

# Get all users
@router.get("/users")
def get_all_users(db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    users = db.query(User).all()
    print(f"[ADMIN] Returning {len(users)} users")
    return users

# Delete a user by ID
@router.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"message": f"User {user.username} deleted successfully"}

# Get all posts
@router.get("/posts")
def get_all_posts(db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    posts = db.query(Post).all()
    print(f"[ADMIN] Returning {len(posts)} posts")
    return posts

# Delete a post by ID
@router.delete("/posts/{post_id}")
def delete_post(post_id: int, db: Session = Depends(get_db), admin: User = Depends(get_admin_user)):
    post = db.query(Post).filter(Post.post_id == post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    db.delete(post)
    db.commit()
    return {"message": f"Post {post.post_id} deleted successfully"}