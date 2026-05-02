from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from services.analysis_pipeline import run_full_analysis

app = FastAPI(title="Verisigil AI Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/ai/full-analysis")
async def full_analysis(image: UploadFile = File(...)):
    return await run_full_analysis(image)