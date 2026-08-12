import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./planwise.db")
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

def init_db():
    from app.models.user import User
    from app.models.plan import Plan
    from app.models.chat import Chat, Message
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Plan).count() == 0:
            db.add_all([
                Plan(code="starter", name="Starter", price=9, tagline="Simple tools for individuals", best_for="Solo users and light usage", max_users=1, max_projects=3, features="Core features,Basic analytics,1 user,3 projects,Community support"),
                Plan(code="growth", name="Growth", price=29, tagline="A balanced choice for growing teams", best_for="Small teams with regular usage", max_users=10, max_projects=15, features="Core features,Advanced analytics,10 users,15 projects,Integrations,Priority support"),
                Plan(code="pro", name="Pro", price=59, tagline="Advanced capabilities for serious teams", best_for="Teams needing automation and reporting", max_users=25, max_projects=9999, features="All Growth features,25 users,Unlimited projects,Automation,Advanced reporting,Priority support"),
                Plan(code="business", name="Business", price=99, tagline="Governance and scale for larger teams", best_for="Departments and high-volume usage", max_users=100, max_projects=9999, features="All Pro features,100 users,SSO,Audit logs,Custom roles,Dedicated support")
            ])
            db.commit()
    finally:
        db.close()
