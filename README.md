# 🧠 AI StudyOS

> **An AI-powered adaptive study platform that turns your study material, goals, deadlines, and performance into a personalized learning system.**

AI StudyOS is a full-stack AI application designed to help students **learn, plan, practice, and track progress** from a single dashboard.

Instead of using separate tools for notes, AI tutoring, timetables, quizzes, and progress tracking, AI StudyOS brings them together into one intelligent study workspace.

---

## 🚀 Features

### 📚 AI-Powered Study Material

Upload your:

* PDF notes
* Syllabus
* Lecture material
* Textbooks
* Previous question papers

AI StudyOS processes the content and makes it searchable for personalized learning.

### 🧠 Document-Grounded AI Tutor

Ask questions about your uploaded material and receive answers grounded in your study resources.

The tutor can provide:

* Simple explanations
* Detailed explanations
* Examples
* Formulas
* Common mistakes
* Follow-up questions

Powered by **Retrieval-Augmented Generation (RAG)**.

### 📅 Adaptive Study Planner

Provide:

* Subjects
* Topics
* Exam dates
* Available study hours
* Current progress

The system generates a personalized study plan and can adjust it when your progress changes.

### 📝 AI Quiz Generator

Generate quizzes directly from your study material.

Supports:

* Multiple-choice questions
* Conceptual questions
* Different difficulty levels
* Automatic evaluation
* Answer explanations

### 📊 Learning Analytics

Track your learning progress through:

* Topic completion
* Quiz accuracy
* Study sessions
* Weak areas
* Strong areas
* Study streaks
* Overall progress

### 🔄 Intelligent Recommendations

AI StudyOS analyzes your performance and recommends:

> **What should I study next?**

Because apparently deciding what to study is sometimes harder than studying itself.

---

# 🏗️ System Architecture

```text
                    ┌───────────────────┐
                    │    AI StudyOS     │
                    └─────────┬─────────┘
                              │
             ┌────────────────┼────────────────┐
             ↓                ↓                ↓
       Study Materials     Goals & Dates    Performance
             │                │                │
             ↓                ↓                ↓
       Document Parser    Study Planner    Analytics Engine
             │                │                │
             ↓                ↓                │
        Text Chunking      AI Scheduler       │
             │                │                │
             ↓                ↓                ↓
         Embeddings ───→ Vector Search ←── Learning Data
             │
             ↓
          FAISS
             │
             ↓
        RAG Pipeline
             │
             ↓
          LLM API
             │
       ┌─────┼─────┐
       ↓     ↓     ↓
     Tutor  Quiz  Recommendations
```

---

# 🛠️ Tech Stack

## Frontend

* React
* Vite
* Tailwind CSS
* Recharts
* Lucide Icons

## Backend

* Python
* FastAPI

## AI / Machine Learning

* Large Language Models
* Retrieval-Augmented Generation
* Embeddings
* Prompt engineering
* Structured AI outputs

## Database

* MongoDB
* MongoDB Atlas

## Vector Search

* FAISS

## Deployment

* Vercel
* Render / Railway
* MongoDB Atlas

---

# 📂 Project Structure

```text
AI-StudyOS/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── hooks/
│   │   ├── services/
│   │   └── App.jsx
│   │
│   ├── package.json
│   └── README.md
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   │
│   │   ├── api/
│   │   │   ├── auth.py
│   │   │   ├── materials.py
│   │   │   ├── planner.py
│   │   │   ├── tutor.py
│   │   │   ├── quiz.py
│   │   │   └── progress.py
│   │   │
│   │   ├── models/
│   │   ├── services/
│   │   │   ├── rag.py
│   │   │   ├── embeddings.py
│   │   │   ├── study_planner.py
│   │   │   └── quiz_generator.py
│   │   │
│   │   └── utils/
│   │
│   ├── requirements.txt
│   └── .env.example
│
├── data/
│   └── sample/
│
├── docs/
│   └── architecture.md
│
├── .gitignore
├── LICENSE
└── README.md
```

---

# ⚙️ How It Works

### 1. Upload

The student uploads notes, PDFs, or other study resources.

### 2. Process

The backend extracts text and divides the material into meaningful chunks.

### 3. Embed

The chunks are converted into vector embeddings.

### 4. Retrieve

When the student asks a question, AI StudyOS searches the vector database for the most relevant information.

### 5. Generate

The retrieved context is provided to the LLM to generate a grounded response.

### 6. Learn

The system records quiz results, completed topics, and study activity.

### 7. Adapt

The planner uses this information to recommend what the student should focus on next.

---

# 🔄 Adaptive Learning Loop

```text
Study
  ↓
Practice
  ↓
Performance Analysis
  ↓
Identify Weak Topics
  ↓
Prioritize Topics
  ↓
Generate Updated Study Plan
  ↓
Study Again
  ↓
Repeat
```

The goal is not simply to generate another timetable.

The goal is to create a **feedback-driven learning system**.

---

# 💻 Getting Started

## Prerequisites

Make sure you have:

* Python 3.10+
* Node.js 18+
* MongoDB
* Git
* An LLM API key

---

## Clone the Repository

```bash
git clone https://github.com/yourusername/AI-StudyOS.git

cd AI-StudyOS
```

---

## Backend Setup

```bash
cd backend

python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create your environment file:

```bash
cp .env.example .env
```

Add your configuration:

```env
OPENAI_API_KEY=your_api_key
MONGODB_URI=your_mongodb_connection_string
```

Start the API:

```bash
uvicorn app.main:app --reload
```

---

# 🎨 Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

The frontend will be available at:

```text
http://localhost:5173
```

The backend API will run at:

```text
http://localhost:8000
```

---

# 🔐 Environment Variables

Never commit API keys or credentials to GitHub.

Example:

```env
OPENAI_API_KEY=
MONGODB_URI=
```

Use `.env` locally and keep it inside `.gitignore`.

---

# 📈 Future Improvements

Planned features include:

* 🎙️ Voice-based AI tutoring
* 📱 Mobile application
* 🌐 Multilingual learning
* 🧑‍🏫 Teacher dashboard
* 📆 Calendar integration
* 🔔 Smart reminders
* 📖 Spaced-repetition system
* 🧩 Flashcard generation
* 🎯 Exam-specific preparation modes
* 🤖 AI-generated revision strategies
* 📊 More advanced learning analytics

---

# 🎯 Project Goals

AI StudyOS is built around four principles:

**Learn → Practice → Analyze → Adapt**

The objective is to create a study system that doesn't just provide information, but understands the student's learning context and continuously adapts to it.

---

# 🤝 Contributing

Contributions are welcome.

```bash
git checkout -b feature/your-feature

git commit -m "feat: add your feature"

git push origin feature/your-feature
```

Open a pull request with a clear description of the changes.

---

# 📜 License

This project is licensed under the **MIT License**.

---

## ⭐ Why AI StudyOS?

Students already have access to:

* AI chatbots
* note-taking applications
* calendars
* quiz platforms
* productivity trackers

The problem is that these tools are disconnected.

**AI StudyOS brings the workflow together into one adaptive learning platform.**

> **Your material. Your goals. Your performance. One intelligent study system.**

---

### 👩‍💻 Built With

**React · FastAPI · Python · MongoDB · FAISS · RAG · LLMs**
