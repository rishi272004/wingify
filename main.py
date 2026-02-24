from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import os
import uuid
import asyncio


from worker import celery_app, analyze_document_task
from db import SessionLocal, AnalysisResult


app = FastAPI(title="Financial Document Analyzer")

# Enable CORS for all origins (for local frontend testing)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Remove run_crew from main.py (now handled by Celery worker)

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Financial Document Analyzer API is running"}


# New: Submit analysis job to Celery and store in DB
@app.post("/analyze")
async def analyze_document_endpoint(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights")
):
    file_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"
    try:
        os.makedirs("data", exist_ok=True)
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        if not query:
            query = "Analyze this financial document for investment insights"
        # Submit Celery task
        task = analyze_document_task.delay(file_path, file.filename, query.strip())
        return {"status": "submitted", "task_id": task.id, "file_processed": file.filename}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error submitting analysis job: {str(e)}")

# New: Endpoint to check job status and get result
@app.get("/result/{task_id}")
def get_analysis_result(task_id: str):
    session = SessionLocal()
    result = session.query(AnalysisResult).filter(AnalysisResult.id == task_id).first()
    if not result:
        session.close()
        return {"status": "not_found", "result": None}
    session.close()
    return {
        "status": result.status,
        "query": result.query,
        "analysis": result.result,
        "file_processed": result.file_name,
        "created_at": str(result.created_at)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=5000, reload=True)