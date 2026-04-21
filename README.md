# 🤖 AI Recruiter Follow-Up System

## 📌 Overview

This project is an intelligent automation system that tracks recruiter interactions and automatically generates follow-up messages based on time intervals.

## 🚀 Features

* Add recruiter details (name, company, last contacted date)
* Configurable follow-up intervals (e.g., every 2 days)
* Background scheduler to check follow-ups automatically
* Auto-generated personalized follow-up messages
* REST API using FastAPI

## 🧠 How It Works

1. User adds recruiter details via API
2. Data is stored in SQLite database
3. Background scheduler runs periodically
4. System checks if follow-up is due
5. Generates message dynamically

## 🛠 Tech Stack

* Python
* FastAPI
* SQLite
* APScheduler

## ▶️ Run Locally

```bash
pip install fastapi uvicorn sqlalchemy apscheduler
uvicorn main:app --reload
```

## 📸 Example Output

```
📧 Follow-up for John (Amazon):

Hi John,

I hope you're doing well. I wanted to follow up regarding my application at Amazon.
I'm very interested in the opportunity and would love to know if there are any updates.
```

## 🔮 Future Enhancements

* Email automation
* LinkedIn integration
* LLM-based message generation
* UI dashboard

---
