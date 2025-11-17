"""
Create a FastAPI application that integrates with OpenAI's API to process resumes.
This application will read resumes from a specified directory, extract text from PDF files,
and use OpenAI's API to analyze the content of the resumes.

The application will also handle file uploads and provide endpoints for resume processing.

- Create an API endpoint to upload resumes.
- Create a function that reads the pdf files using the PyPDF2 library and extracts text.
- Use OpenAI's API to analyze the extracted text.
"""

from fastapi import FastAPI, UploadFile
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.parsepdf import parse_pdf
from app.agents.resume_extractor_agent import analyze_resume
from app.agents.jd_extractor_agent import analyze_jd
from app.agents.candidate_evaluation_agent import evaluate_candidate
import json

app = FastAPI()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # React frontend
        "http://localhost:3001",  # React frontend (alternate port)
        "http://localhost:5173",  # Vite frontend
        "http://localhost:8501",  # Streamlit frontend
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:8501",
    ],
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all headers
)

@app.post("/screening/")
async def upload_resume(resume: UploadFile):
    """
    Endpoint to upload a resume file.
    """
    try:
        print("Received resume file:", resume.filename)

        # Parse resume PDF
        print("Parsing PDF file...")
        resume_text = parse_pdf(resume.file)
        print(f"Extracted {len(resume_text)} characters from resume")
        
        if not resume_text or len(resume_text.strip()) < 50:
            return JSONResponse(
                status_code=400,
                content={"error": "Failed to extract text from resume. Please ensure the PDF is readable."}
            )

        # Analyze resume
        print("Calling resume analyzer...")
        candidate_details = analyze_resume(resume_text)
        print("Resume analyzer returned:", len(candidate_details) if candidate_details else 0, "characters")
        print("Candidate details:", candidate_details)
        
        try:
            candidate_json = json.loads(candidate_details)
            if "error" in candidate_json:
                return JSONResponse(
                    status_code=500,
                    content={"error": f"Resume analysis failed: {candidate_json['error']}"}
                )
        except json.JSONDecodeError:
            return JSONResponse(
                status_code=500,
                content={"error": f"Invalid response from resume analyzer: {candidate_details[:200]}"}
            )

        # Parse job description
        try:
            with open("resources/job_description.pdf", "rb") as file:
                jd_text = parse_pdf(file)
        except FileNotFoundError:
            return JSONResponse(
                status_code=404,
                content={"error": "Job description file not found. Please add resources/job_description.pdf"}
            )

        # Analyze job description
        jd_details = analyze_jd(jd_text)
        try:
            jd_json = json.loads(jd_details)
            if "error" in jd_json:
                return JSONResponse(
                    status_code=500,
                    content={"error": f"Job description analysis failed: {jd_json['error']}"}
                )
        except json.JSONDecodeError:
            return JSONResponse(
                status_code=500,
                content={"error": f"Invalid response from JD analyzer: {jd_details[:200]}"}
            )

        # Evaluate candidate
        evaluation = evaluate_candidate(candidate_details, jd_details)
        print("Evaluation result:", evaluation)

        # Parse evaluation result
        try:
            result_json = json.loads(evaluation)
            return JSONResponse(content=result_json)
        except json.JSONDecodeError:
            return JSONResponse(
                status_code=500,
                content={
                    "error": "Failed to parse evaluation result",
                    "raw_response": evaluation[:500]
                }
            )

    except Exception as e:
        print(f"Error processing resume: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"error": f"An unexpected error occurred: {str(e)}"}
        )
    
    