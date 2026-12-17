from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status

from app.services.resume_service import ResumeService
from app.utils.auth_dependency import get_current_user

router = APIRouter(prefix="/resume", tags=["Resume"])
MAX_RESUME_BYTES = 10 * 1024 * 1024


@router.post("/analyze")
async def analyze_resume(
    file: UploadFile = File(...),
    current_user=Depends(get_current_user),
):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please upload a PDF resume.",
        )

    content = await file.read()
    if len(content) > MAX_RESUME_BYTES:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail="Resume must be 10 MB or smaller.",
        )
    if not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The uploaded file is not a valid PDF.",
        )

    # ResumeService reads the UploadFile, so rewind after validation.
    await file.seek(0)
    return await ResumeService.analyze_resume(file)
