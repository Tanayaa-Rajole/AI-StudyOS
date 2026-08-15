from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from uuid import uuid4
from .storage import load, save, add, now
from .services.documents import extract, chunks
from .services.retrieval import retrieve
from .services.ai import tutor, quiz, plan

app=FastAPI(title="AI StudyOS API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173","http://127.0.0.1:5173"], allow_methods=["*"], allow_headers=["*"])

class TutorReq(BaseModel):
    question:str
    subject:str|None=None

class PlanReq(BaseModel):
    exam_date:str
    daily_hours:float=Field(2,gt=0,le=12)
    subjects:list[str]
    topics:list[str]
    current_progress:int=Field(0,ge=0,le=100)

class QuizReq(BaseModel):
    topic:str
    count:int=Field(5,ge=1,le=15)
    difficulty:str="medium"

class ProgressReq(BaseModel):
    topic:str
    completed:bool=True
    quiz_score:int|None=Field(None,ge=0,le=100)
    minutes:int=Field(30,ge=1,le=600)

@app.get("/")
def root(): return {"name":"AI StudyOS","status":"running"}

@app.get("/api/health")
def health(): return {"status":"healthy"}

@app.get("/api/materials")
def materials(): return load()["materials"]

@app.post("/api/materials/upload")
async def upload(file:UploadFile=File(...)):
    if not file.filename.lower().endswith((".pdf",".txt",".md")):
        raise HTTPException(400,"Only PDF, TXT and MD files are supported.")
    data=await file.read()
    text=extract(file.filename,data); parts=chunks(text)
    if not parts: raise HTTPException(400,"No readable text found.")
    mid=str(uuid4()); state=load()
    state["materials"].append({"id":mid,"name":file.filename,"chunks":len(parts),"characters":len(text)})
    state["chunks"] += [{"id":f"{mid}-{i}","source":file.filename,"text":c} for i,c in enumerate(parts)]
    save(state)
    return {"message":"Material processed","name":file.filename,"chunks":len(parts)}

@app.post("/api/tutor/ask")
def ask(req:TutorReq):
    rs=retrieve(req.question)
    context="\n\n".join(f"[{r['source']}]\n{r['text']}" for r in rs)
    return {"answer":tutor(req.question,context),"sources":[{"source":r["source"],"score":r["score"]} for r in rs]}

@app.post("/api/planner/generate")
def planner(req:PlanReq):
    return plan(req.exam_date,req.daily_hours,req.subjects,req.topics,req.current_progress)

@app.post("/api/quiz/generate")
def quiz_api(req:QuizReq):
    rs=retrieve(req.topic,6); context="\n\n".join(r["text"] for r in rs)
    return quiz(req.topic,req.count,req.difficulty,context)

@app.post("/api/progress/log")
def progress(req:ProgressReq):
    return add("sessions",{**req.model_dump(),"timestamp":now()})

@app.get("/api/progress/summary")
def summary():
    s=load(); sessions=s["sessions"]
    scores=[x["quiz_score"] for x in sessions if x.get("quiz_score") is not None]
    return {"study_minutes":sum(x.get("minutes",0) for x in sessions),
            "completed_topics":sum(1 for x in sessions if x.get("completed")),
            "average_quiz_score":round(sum(scores)/len(scores),1) if scores else 0,
            "sessions":len(sessions),"materials":len(s["materials"])}
