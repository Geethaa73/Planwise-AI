
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import init_db
from app.routers.auth import router as auth_router
from app.routers.plans import router as plans_router
from app.routers.recommendation import router as recommendation_router
from app.routers.chat import router as chat_router


app = FastAPI(
    title="PlanWise AI API",
    version="1.0.0",
)


# --------------------------------------------------
# CORS
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------------------------------------
# Database
# --------------------------------------------------

@app.on_event("startup")
def startup():
    init_db()


# --------------------------------------------------
# Root endpoint
# --------------------------------------------------

@app.get("/")
def root():
    return {
        "message": "PlanWise AI API is running",
        "docs": "/docs",
    }


# --------------------------------------------------
# API Routes
# --------------------------------------------------

app.include_router(
    auth_router,
    prefix="/api/auth",
    tags=["Auth"],
)

app.include_router(
    plans_router,
    prefix="/api/plans",
    tags=["Plans"],
)

app.include_router(
    recommendation_router,
    prefix="/api/recommend",
    tags=["Recommendation"],
)

app.include_router(
    chat_router,
    prefix="/api/chat",
    tags=["Chat"],
)

