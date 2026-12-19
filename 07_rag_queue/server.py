from dotenv import load_dotenv
from fastapi import FastAPI, Query
from .client.rq_client import queue
from .queues.worker import process_query

load_dotenv()
app = FastAPI()
    
@app.get("/")
async def root():
    return {"status": "Server is up and running!"}

@app.post("/chat")
def chat(
        query: str = Query(..., description="The query to send to the RAG system.")
):
    job = queue.enqueue(process_query, query)

    return {"job_id": job.id, "status": "Job enqueued successfully."}

@app.get("/job_status/{job_id}")
def get_job_status(job_id: str):
    job = queue.fetch_job(job_id)
    if job:
        return {"job_id": job.id, "status": job.get_status(), "result": job.result}
    else:
        return {"error": "Job not found."}
