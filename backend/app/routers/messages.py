from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.message import Message
from app.models.user import User
from app.routers.auth import get_current_user

router = APIRouter(prefix="/messages", tags=["Messages"])

@router.post("/send/{receiver_id}")
def send_message(
    receiver_id: int,
    content: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Send a message to another user."""

    if receiver_id == current_user.user_id:
        raise HTTPException(status_code=400, detail="You cannot message yourself.")

    receiver = db.query(User).filter(User.user_id == receiver_id).first()
    if not receiver:
        raise HTTPException(status_code=404, detail="Receiver not found.")

    message = Message(
        sender_id=current_user.user_id,
        receiver_id=receiver_id,
        content=content
    )

    db.add(message)
    db.commit()
    db.refresh(message)

    return {"message": "Message sent", "data": message}

@router.get("/chat/{other_user_id}")
def get_chat_messages(
    other_user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all messages between current user and another user."""

    messages = db.query(Message).filter(
        ((Message.sender_id == current_user.user_id) & (Message.receiver_id == other_user_id)) |
        ((Message.sender_id == other_user_id) & (Message.receiver_id == current_user.user_id))
    ).order_by(Message.created_at.asc()).all()

    return {"total": len(messages), "messages": messages}

@router.put("/read/{message_id}")
def mark_message_read(
    message_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Mark a message as read."""

    message = db.query(Message).filter(
        Message.message_id == message_id,
        Message.receiver_id == current_user.user_id
    ).first()

    if not message:
        raise HTTPException(status_code=404, detail="Message not found or unauthorized.")

    message.is_read = 1
    db.commit()

    return {"message": "Message marked as read"}

