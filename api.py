from fastapi import FastAPI
from pydantic import BaseModel, Field
from src.pipeline import analyze_message

app = FastAPI(
    title="CyberSieve Threat Intelligence API",
    version="1.0.0",
    description="Production-grade REST API for real-time SMS spam and URL phishing detection."
)

class MessageIn(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000)

@app.get("/health")
def health_check():
    return {"status": "active", "system": "CyberSieve Engine online"}

@app.post("/analyze")
def analyze_threat(body: MessageIn):
    result = analyze_message(body.text)
    return result