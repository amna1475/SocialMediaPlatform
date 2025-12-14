from fastapi import FastAPI
from app.routers import auth,user,posts,likes,hashtags,notifications,comments,follows,story,messages
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
# Base.metadata.create_all(bind=engine)

app = FastAPI(title="Social Media App")

# Allow frontend apps to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],   # In production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------- Include Routers with /api prefix --------------------
app.include_router(auth.router, prefix="/api")
app.include_router(user.router, prefix="/api")
app.include_router(posts.router, prefix="/api")
app.include_router(comments.router, prefix="/api")
app.include_router(likes.router, prefix="/api")
app.include_router(follows.router, prefix="/api")
app.include_router(messages.router, prefix="/api")
app.include_router(story.router, prefix="/api")
app.include_router(hashtags.router, prefix="/api")
app.include_router(notifications.router, prefix="/api")

@app.get("/")
def read_root():
    return {"message": "Welcome to Social Media Platform API"}