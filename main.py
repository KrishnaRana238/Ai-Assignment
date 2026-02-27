from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid
import asyncio

from crewai import Crew, Process
from agents import financial_analyst, investment_advisor, risk_assessor, verifier
from task import (
    analyze_financial_document as analyze_task,
    investment_analysis as investment_task,
    risk_assessment as risk_task,
    verification as verify_task
)

app = FastAPI(title="Financial Document Analyzer")


def save_output_file(endpoint: str, file_name: str, query: str, analysis: str):
    os.makedirs("outputs", exist_ok=True)
    output_id = str(uuid.uuid4())
    output_path = f"outputs/{endpoint}_{output_id}.txt"
    with open(output_path, "w") as f:
        f.write(f"Endpoint: {endpoint}\n")
        f.write(f"Original file: {file_name}\n")
        f.write(f"Query: {query}\n\n")
        f.write(f"Analysis:\n{analysis}\n")
    return output_path

def run_crew(query: str, file_path: str = "data/sample.pdf", agent=None, task=None):
    """Run a crew with the specified agent and task"""
    if agent is None:
        agent = financial_analyst
    if task is None:
        task = analyze_financial_document
    crew = Crew(
        agents=[agent],
        tasks=[task],
        process=Process.sequential,
    )
    result = crew.kickoff({'query': query, 'file_path': file_path})
    return result

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Financial Document Analyzer API is running"}

def save_uploaded_file(file: UploadFile):
    file_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"
    os.makedirs("data", exist_ok=True)
    with open(file_path, "wb") as f:
        content = file.file.read()
        f.write(content)
    return file_path

@app.post("/analyze")
async def analyze_financial_document(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights")
):
    file_path = save_uploaded_file(file)
    response = None
    try:
        if not query:
            query = "Analyze this financial document for investment insights"
        response = run_crew(query=query.strip(), file_path=file_path, agent=financial_analyst, task=analyze_task)
        output_path = save_output_file("analyze", file.filename, query, str(response))
        return {
            "status": "success",
            "query": query,
            "analysis": str(response),
            "file_processed": file.filename,
            "output_file": output_path
        }
    finally:
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass

    # Additional endpoints for other tasks


    @app.post("/investment-analysis")
    async def investment_analysis_endpoint(
        file: UploadFile = File(...),
        query: str = Form(default="Provide investment analysis for this document")
    ):
        file_path = save_uploaded_file(file)
        response = None
        try:
            if not query:
                query = "Provide investment analysis for this document"
            response = run_crew(query=query.strip(), file_path=file_path, agent=investment_advisor, task=investment_task)
            output_path = save_output_file("investment_analysis", file.filename, query, str(response))
            return {
                "status": "success",
                "query": query,
                "analysis": str(response),
                "file_processed": file.filename,
                "output_file": output_path
            }
        finally:
            if os.path.exists(file_path):
                try:
                    os.remove(file_path)
                except:
                    pass



    @app.post("/risk-assessment")
    async def risk_assessment_endpoint(
        file: UploadFile = File(...),
        query: str = Form(default="Assess the risk in this document")
    ):
        file_path = save_uploaded_file(file)
        response = None
        try:
            if not query:
                query = "Assess the risk in this document"
            response = run_crew(query=query.strip(), file_path=file_path, agent=risk_assessor, task=risk_task)
            output_path = save_output_file("risk_assessment", file.filename, query, str(response))
            return {
                "status": "success",
                "query": query,
                "analysis": str(response),
                "file_processed": file.filename,
                "output_file": output_path
            }
        finally:
            if os.path.exists(file_path):
                try:
                    os.remove(file_path)
                except:
                    pass



    @app.post("/verify-document")
    async def verify_document_endpoint(
        file: UploadFile = File(...),
        query: str = Form(default="Verify if this is a financial document")
    ):
        file_path = save_uploaded_file(file)
        response = None
        try:
            if not query:
                query = "Verify if this is a financial document"
            response = run_crew(query=query.strip(), file_path=file_path, agent=verifier, task=verify_task)
            output_path = save_output_file("verify_document", file.filename, query, str(response))
            return {
                "status": "success",
                "query": query,
                "analysis": str(response),
                "file_processed": file.filename,
                "output_file": output_path
            }
        finally:
            if os.path.exists(file_path):
                try:
                    os.remove(file_path)
                except:
                    pass

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)