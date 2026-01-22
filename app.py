from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from explainer import explain

app = FastAPI(title="Analogy Explainer", version="0.1")

class ExplainRequest(BaseModel):
    topic: str
    level: str = "beginner"
    
@app.get("/")
def root():
    return {
        "message": "Analogy Explainer API is running",
        "endpoints": ["/health", "/explain", "/docs"]
    }

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/explain")
def explain_route(payload: ExplainRequest):
    topic = (payload.topic or "").strip()
    level = (payload.level or "beginner").strip()

    if not topic:
        raise HTTPException(status_code=400, detail="topic is required")

    result = explain(topic, level)
    return result
