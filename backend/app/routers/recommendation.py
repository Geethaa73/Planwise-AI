from fastapi import APIRouter
from app.database import SessionLocal
from app.models.plan import Plan
from app.schemas.recommendation import RecommendationRequest
from app.services.recommendation_service import recommend
router=APIRouter()
@router.post("")
def get_recommendation(data: RecommendationRequest):
    db=SessionLocal()
    try: return recommend(data, db.query(Plan).all())
    finally: db.close()
