import os
from celery import Celery
from db import SessionLocal, AnalysisResult
from crew_runner import run_crew

celery_app = Celery(
    "worker",
    broker=os.environ.get("CELERY_BROKER_URL", "redis://localhost:6379/0"),
    backend=os.environ.get("CELERY_RESULT_BACKEND", "redis://localhost:6379/0")
)

@celery_app.task(bind=True)
def analyze_document_task(self, file_path, file_name, query):
    session = SessionLocal()
    # Set DB record ID to Celery task ID
    result_record = AnalysisResult(id=self.request.id, file_name=file_name, query=query, status="processing")
    session.add(result_record)
    session.commit()
    try:
        result = run_crew(query=query, file_path=file_path)
        result_record.result = str(result)
        result_record.status = "completed"
    except Exception as e:
        result_record.result = str(e)
        result_record.status = "failed"
    session.commit()
    session.close()
    return result_record.id
