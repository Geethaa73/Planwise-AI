from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException
from app.database import SessionLocal
from app.models.chat import Chat, Message
from app.schemas.chat import ChatMessageRequest
from app.services.chat_service import local_reply, llm_reply

router=APIRouter()

@router.get("/history/{user_id}")
def history(user_id:int):
    db=SessionLocal()
    try:
        chats=db.query(Chat).filter(Chat.user_id==user_id).order_by(Chat.updated_at.desc()).all()
        return [{"id":c.id,"title":c.title,"updated_at":c.updated_at.isoformat()} for c in chats]
    finally: db.close()

@router.get("/{chat_id}")
def get_chat(chat_id:int):
    db=SessionLocal()
    try:
        c=db.query(Chat).filter(Chat.id==chat_id).first()
        if not c: raise HTTPException(404,"Chat not found")
        ms=db.query(Message).filter(Message.chat_id==chat_id).order_by(Message.id).all()
        return {"id":c.id,"title":c.title,"messages":[{"id":m.id,"role":m.role,"content":m.content} for m in ms]}
    finally: db.close()

@router.post("")
async def send(data:ChatMessageRequest):
    db=SessionLocal()
    try:
        if data.chat_id:
            chat=db.query(Chat).filter(Chat.id==data.chat_id, Chat.user_id==data.user_id).first()
            if not chat: raise HTTPException(404,"Chat not found")
        else:
            title=" ".join(data.message.split())[:60] or "New conversation"
            chat=Chat(user_id=data.user_id,title=title)
            db.add(chat); db.commit(); db.refresh(chat)
        previous=db.query(Message).filter(Message.chat_id==chat.id).order_by(Message.id).all()
        context=[{"role":m.role,"content":m.content} for m in previous]
        db.add(Message(chat_id=chat.id,role="user",content=data.message.strip())); db.commit()
        reply=await llm_reply(data.message,context)
        db.add(Message(chat_id=chat.id,role="assistant",content=reply))
        chat.updated_at=datetime.now(timezone.utc); db.commit()
        return {"chat_id":chat.id,"title":chat.title,"reply":reply}
    finally: db.close()
