from fastapi import APIRouter
from app.database import SessionLocal
from app.models.plan import Plan

router=APIRouter()
def serialize(p): return {"code":p.code,"name":p.name,"price":p.price,"tagline":p.tagline,"best_for":p.best_for,"max_users":p.max_users,"max_projects":p.max_projects,"features":p.features.split(",")}
@router.get("")
def plans():
    db=SessionLocal()
    try: return [serialize(p) for p in db.query(Plan).order_by(Plan.price).all()]
    finally: db.close()
