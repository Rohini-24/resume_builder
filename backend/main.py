from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from resume_generator import generate_resume
from supabase_client import upload_to_bucket

app = FastAPI()

class Resume(BaseModel):
    name: str
    email: str
    phone: str
    summary: str
    skills: str
    education: str
    experience: str
    projects: str

@app.post("/generate-resume")
async def create_resume(data: Resume):

    # Generate PDF
    pdf_path = generate_resume(data.dict(), "resume.pdf")

    # Upload to Supabase → FIXED
    supabase_url = upload_to_bucket(pdf_path, "resume.pdf")

    return FileResponse(
        path=pdf_path,
        media_type="application/pdf",
        filename="resume.pdf",
        headers={"supabase-url": supabase_url}
    )
