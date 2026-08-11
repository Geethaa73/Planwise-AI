# PlanWise AI — Plan Recommendation Assistant (Pricing Bot)

PlanWise AI is an end-to-end demo application for the company requirement: a conversational assistant that asks about user needs, recommends the most suitable simulated pricing plan, and clearly explains the recommendation.

## Included features

- Minimalist SaaS-style home page
- Custom PlanWise AI logo asset
- Login and registration
- User profile
- Persistent light/dark mode
- Sidebar navigation
- New chat
- Persistent previous-chat history
- Reopen any saved conversation
- Conversational PlanWise AI assistant
- Optional LLM integration
- Rule-based recommendation engine
- Explainable recommendation reasons
- Plan comparison page
- Upgrade suggestions
- Responsive desktop/tablet/mobile UI
- FastAPI backend + SQLite database

## Tech stack

Frontend: React, Vite, React Router, Lucide React, CSS

Backend: Python, FastAPI, SQLAlchemy, Pydantic

Database: SQLite by default

## Project structure

```text
planwise-ai-complete/
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── routers/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── database.py
│   │   └── main.py
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── assets/planwise-logo.svg
│   │   ├── App.jsx
│   │   ├── api.js
│   │   ├── main.jsx
│   │   └── styles.css
│   ├── package.json
│   └── index.html
└── README.md
```

## Run backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

Windows activation:

```powershell
.venv\Scripts\activate
```

Backend docs: http://localhost:8000/docs

## Run frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open: http://localhost:5173

## Simulated pricing

- Starter — $9/month
- Growth — $29/month
- Pro — $59/month
- Business — $99/month

These prices/features are simulated for the project demonstration.

## Demo flow

1. Register an account.
2. Open **Recommend**.
3. Enter team size, budget, usage, goal and support.
4. View the recommended plan and reasons.
5. Open **Chat** and ask follow-up questions.
6. Refresh/open another page and verify the chat appears in **Recent chats**.
7. Click the previous chat to reopen it.
8. Open **Plans** for comparison.
9. Open **Profile** to show account information.
10. Toggle light/dark mode.
