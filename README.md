# AI StudyOS 🧠

AI StudyOS is an adaptive AI study platform combining document-grounded tutoring, study planning, quiz generation, and progress analytics.

## Stack
React + Vite · FastAPI · Python · FAISS-style local retrieval via TF-IDF · optional OpenAI API

## Run
### Backend
```bash
cd backend
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173.

Without an API key, the app still runs with local retrieval and deterministic fallback responses. Add `OPENAI_API_KEY` to `.env` for generated AI answers, quizzes, and plans.

## Features
- PDF/TXT/MD upload and text chunking
- Grounded AI tutor
- Adaptive study-plan generator
- AI quiz generator
- Progress analytics
- Persistent local JSON state

## Architecture
Upload → Extract → Chunk → Retrieve → LLM → Tutor/Quiz/Planner → Progress
