from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from nlp.parser import analyze_text_structure
from nlp.structure_classifier import classify_structure
from nlp.grammar_detector import detect_grammar
from nlp.cefr_classifier import CEFRClassifier


app = FastAPI()



class TextRequest(BaseModel):
    text: str

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Backend is running"}

@app.post("/analyze")
def analyze_text(request: TextRequest):
    analysis=analyze_text_structure(request.text)
    structure=classify_structure(analysis)
    grammar_patterns=detect_grammar(request.text)
    cefr_classifier=CEFRClassifier("AbdulSami/bert-base-cased-cefr")
    cefr_result=cefr_classifier.predict(request.text)

    return {
        "original_text": request.text,
        "structureType": structure,
        "grammarPatterns":grammar_patterns,
        "cefr":cefr_result,
        "details":analysis
    }