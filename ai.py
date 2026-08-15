import json
from ..config import OPENAI_API_KEY, OPENAI_MODEL

client=None
if OPENAI_API_KEY:
    try:
        from openai import OpenAI
        client=OpenAI(api_key=OPENAI_API_KEY)
    except Exception:
        pass

def llm(system, user):
    if not client: return None
    r=client.chat.completions.create(
        model=OPENAI_MODEL, temperature=0.3,
        messages=[{"role":"system","content":system},{"role":"user","content":user}]
    )
    return r.choices[0].message.content

def tutor(question, context):
    prompt=f"""STUDY CONTEXT:
{context or "No matching uploaded material."}

QUESTION:
{question}"""
    result=llm(
        "You are AI StudyOS, a precise study tutor. Use the supplied context when possible. Do not invent facts. Give a concise explanation, an example, and one takeaway.",
        prompt
    )
    if result: return result
    if context: return "### Grounded context\n\n"+context[:2200]+"\n\n*Add OPENAI_API_KEY for generated explanations.*"
    return "No relevant uploaded material was found. Upload notes first."

def quiz(topic, count, difficulty, context):
    result=llm(
        'Return ONLY JSON: {"questions":[{"question":"...","options":["A","B","C","D"],"answer":0,"explanation":"..."}]}',
        f"Topic: {topic}\nDifficulty: {difficulty}\nCount: {count}\nContext:\n{context or 'Use general educational knowledge.'}"
    )
    if result:
        try:
            return json.loads(result.replace("```json","").replace("```","").strip())
        except Exception: pass
    return {"questions":[
        {"question":f"Which option best represents a core concept of {topic}?",
         "options":[f"A fundamental idea in {topic}","An unrelated concept","A random event","None of these"],
         "answer":0,"explanation":"The first option is topic-focused. Configure OPENAI_API_KEY for generated questions."}
        for _ in range(count)
    ]}

def plan(exam_date, hours, subjects, topics, progress):
    result=llm(
        'Return ONLY JSON: {"days":[{"day":"Day 1","focus":"...","tasks":["..."]}]}',
        f"Exam: {exam_date}\nHours/day: {hours}\nSubjects: {subjects}\nTopics: {topics}\nProgress: {progress}%"
    )
    if result:
        try: return json.loads(result.replace("```json","").replace("```","").strip())
        except Exception: pass
    topics=topics or ["Revision"]
    return {"days":[
        {"day":f"Day {i+1}","focus":topics[i%len(topics)],
         "tasks":[f"Study {topics[i%len(topics)]} for {hours*.6:.1f}h",
                  "Practice questions for 20 minutes","Review previous material for 15 minutes"]}
        for i in range(min(10,max(1,len(topics)*2)))
    ]}
