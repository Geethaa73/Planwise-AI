from fastapi import APIRouter, HTTPException
from app.database import SessionLocal
from app.models.user import User
from app.schemas.auth import RegisterRequest, LoginRequest
from app.services.auth_service import hash_password, verify_password, demo_token

router = APIRouter()

def user_out(u): return {"id":u.id,"name":u.name,"email":u.email,"created_at":u.created_at.isoformat()}

@router.post("/register")
def register(data: RegisterRequest):
    db = SessionLocal()
    try:
        email = data.email.lower()
        if db.query(User).filter(User.email == email).first(): raise HTTPException(409, "An account with this email already exists.")
        u = User(name=data.name.strip(), email=email, password_hash=hash_password(data.password))
        db.add(u); db.commit(); db.refresh(u)
        return {"user":user_out(u),"token":demo_token(u.id)}
    finally: db.close()

@router.post("/login")
def login(data: LoginRequest):
    db = SessionLocal()
    try:
        u = db.query(User).filter(User.email == data.email.lower()).first()
        if not u or not verify_password(data.password, u.password_hash): raise HTTPException(401, "Invalid email or password.")
        return {"user":user_out(u),"token":demo_token(u.id)}
    finally: db.close()
