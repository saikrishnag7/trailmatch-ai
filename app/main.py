import json
from pathlib import Path

import bm25s
from fastapi import FastAPI
from pydantic import BaseModel, Field

APP_DIR = Path(__file__).resolve().parent
trials = json.loads((APP_DIR / "sample_trials.json").read_text())

# Build the BM25 index ONCE, at startup, not on every request
texts = [f"{t['title']} {' '.join(t['conditions'])} {t['summary']} {t['eligibility']}" for t in trials]
retriever = bm25s.BM25()
retriever.index(bm25s.tokenize(texts, stopwords="en"))

app = FastAPI(title="TrialMatch AI")


class MatchRequest(BaseModel):
    patient_text: str = Field(min_length=10, max_length=5000)
    k: int = Field(default=5, ge=1, le=20)


@app.get("/")
def home():
    return {"message": "TrialMatch AI is running. Research demo only. Not medical advice."}


@app.post("/match")
def match(req: MatchRequest):
    results, scores = retriever.retrieve(bm25s.tokenize([req.patient_text], stopwords="en"), k=req.k)
    matches = []
    for pos, score in zip(results[0], scores[0]):
        t = trials[pos]
        # TODO: append a dict with nct_id, title, conditions, score (as a float rounded to 2)
        #       and a link: f"https://clinicaltrials.gov/study/{t['nct_id']}"
        matches.append({
            "nct_id":t.get("nct_id"),       # from t
            "title": t.get("title"),        # from t
            "conditions": t.get("conditions"),   # from t
            "score": round(float(score),2),        # the BM25 score: a float, rounded to 2 decimals
            "link": f"https://clinicaltrials.gov/study/{t['nct_id']}" ,         # f"https://clinicaltrials.gov/study/{t['nct_id']}"
        }
        )

    return {"matches": matches}