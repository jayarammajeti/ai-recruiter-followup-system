from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from datetime import datetime
from apscheduler.schedulers.background import BackgroundScheduler
from message_generator import generate_message

from database import SessionLocal
from models import Recruiter

app = FastAPI()

# ---------------- INPUT MODEL ----------------
class RecruiterInput(BaseModel):
    name: str
    company: str
    last_contacted: str  # format: YYYY-MM-DD
    followup_days: int

# ---------------- DB CONNECTION ----------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------- API ROUTES ----------------
@app.get("/")
def home():
    return {"message": "Follow-up system running"}

@app.post("/add-recruiter")
def add_recruiter(data: RecruiterInput, db: Session = Depends(get_db)):
    new_entry = Recruiter(
        name=data.name,
        company=data.company,
        last_contacted=data.last_contacted,
        followup_days=data.followup_days
    )

    db.add(new_entry)
    db.commit()
    db.refresh(new_entry)

    return {"message": "Recruiter added"}

@app.get("/recruiters")
def get_all(db: Session = Depends(get_db)):
    return db.query(Recruiter).all()

# ---------------- SCHEDULER LOGIC ----------------
def check_followups():
    db = SessionLocal()
    recruiters = db.query(Recruiter).all()

    today = datetime.today().date()

    print("\n--- Checking Follow-ups ---")

    for r in recruiters:
        last_date = datetime.strptime(r.last_contacted, "%Y-%m-%d").date()
        diff = (today - last_date).days

        if diff >= r.followup_days:
            message = generate_message(r.name, r.company)
            print(f"\n📧 Follow-up for {r.name} ({r.company}):")
            print(message)
    
    db.close()

# ---------------- START SCHEDULER ----------------
scheduler = BackgroundScheduler()
scheduler.add_job(check_followups, "interval", minutes=1)  # runs every 1 min
scheduler.start()