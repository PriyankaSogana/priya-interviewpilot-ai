from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.schemas.answer_schema import SubmitAnswerRequest, SubmitAnswerResponse
from app.schemas.end_interview_schema import EndInterviewRequest
from app.schemas.interview_schema import StartInterviewRequest
from app.services.interview_service import end_interview, start_interview, submit_answer
from app.utils.auth_dependency import get_current_user

router = APIRouter(prefix="/interview", tags=["Interview"])


@router.post("/submit-answer", response_model=SubmitAnswerResponse)
def submit_answer_api(
    request: SubmitAnswerRequest,
    current_user=Depends(get_current_user),
):
    try:
        return submit_answer(request, current_user["user_id"])
    except PermissionError as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc


@router.post("/start")
def interview(
    request: StartInterviewRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    return start_interview(db, current_user["user_id"], request)


@router.post("/end")
def end(
    request: EndInterviewRequest,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        return end_interview(db, request, current_user["user_id"])
    except PermissionError as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
