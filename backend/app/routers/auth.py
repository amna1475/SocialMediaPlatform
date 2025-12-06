from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.token import Token
from app.schemas.user import UserCreate, User as UserSchema
from app.utils.jwt_handler import create_jwt_token, decode_jwt_token
from app.utils.password_hash import get_password_hash, verify_password


router = APIRouter(prefix="/auth", tags=["Authentication"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

# ---------------------- GET CURRENT USER ----------------------
def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    payload = decode_jwt_token(token)

    if payload is None:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    user = db.query(User).filter(User.user_id == payload["user_id"]).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user


# ---------------------- REGISTER ----------------------
@router.post("/register", response_model=UserSchema, status_code=status.HTTP_201_CREATED)
def register(user_data: UserCreate, db: Session = Depends(get_db)):

    if db.query(User).filter(User.username == user_data.username).first():
        raise HTTPException(400, "Username already registered")

    if db.query(User).filter(User.email == user_data.email).first():
        raise HTTPException(400, "Email already registered")

    hashed_password = get_password_hash(user_data.password)

    db_user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_password,
        profile_info=user_data.profile_info,
        profile_picture=user_data.profile_picture
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


# ---------------------- LOGIN ----------------------
@router.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(User.username == form_data.username).first()

    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # TOKEN EXPIRES IN 4 HOURS (based on jwt_handler)
    access_token_expires = timedelta(hours=4)

    # Create JWT
    access_token = create_jwt_token(user_id=user.user_id)

    return {"access_token": access_token, "token_type": "bearer"}
