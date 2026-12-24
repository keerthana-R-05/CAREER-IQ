<<<<<<< HEAD

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.api.deps import current_user
from app.models.entities import Analysis, AssessmentAttempt
=======
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.database.session import get_db
from app.api.deps import current_user
from app.models.entities import Analysis
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
from app.schemas.contracts import AnalysisRequest
from app.agents.orchestrator import run_analysis
from app.services.resume_parser import extract_text

<<<<<<< HEAD
router = APIRouter(
    prefix="/api/analyses",
    tags=["Resume and Analysis"]
)


@router.post("")
def create_analysis(
    payload: AnalysisRequest,
    db: Session = Depends(get_db),
    user=Depends(current_user)
):
    if payload.mode == "target" and not payload.target_role.strip():
        raise HTTPException(
            status_code=422,
            detail="Target role is required in Target Job Analysis mode"
        )

    if not payload.resume_text.strip():
        raise HTTPException(
            status_code=422,
            detail="Resume text is required"
        )

    output = run_analysis(
        payload.resume_text,
        payload.target_role,
        payload.job_description,
        payload.mode
    )

    row = Analysis(
        user_id=user.id,
        mode=payload.mode,
        target_role=payload.target_role,
        detected_role=output["requirements"]["detected_role"],
        resume_text=payload.resume_text,
        profile=output["profile"],
        requirements=output["requirements"]
    )

    db.add(row)
    db.commit()
    db.refresh(row)

    return {"id": row.id, **output}


@router.post("/upload")
async def upload_resume(
    file: UploadFile = File(...),
    target_role: str = Form(""),
    mode: str = Form("target"),
    job_description: str = Form(""),
    db: Session = Depends(get_db),
    user=Depends(current_user)
):
    content = await file.read()

    try:
        text = extract_text(
            file.filename or "resume.txt",
            content
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=415,
            detail=str(exc)
        )

    if not text.strip():
        raise HTTPException(
            status_code=422,
            detail="No readable text found in the uploaded resume"
        )

    if mode == "target" and not target_role.strip():
        raise HTTPException(
            status_code=422,
            detail="Target role is required in Target Job Analysis mode"
        )

    output = run_analysis(
        text,
        target_role,
        job_description,
        mode
    )

    row = Analysis(
        user_id=user.id,
        mode=mode,
        target_role=target_role,
        detected_role=output["requirements"]["detected_role"],
        resume_filename=file.filename or "",
        resume_text=text,
        profile=output["profile"],
        requirements=output["requirements"]
    )

    db.add(row)
    db.commit()
    db.refresh(row)

    return {"id": row.id, **output}


# NEW: Dashboard statistics endpoint
@router.get("/dashboard")
def dashboard_stats(
    db: Session = Depends(get_db),
    user=Depends(current_user)
):
    analyses = db.query(Analysis).filter(
        Analysis.user_id == user.id
    ).all()

    total_analyses = len(analyses)

    # Fetch all submitted assessments belonging to this user.
    attempts = db.query(AssessmentAttempt).join(
        Analysis,
        AssessmentAttempt.analysis_id == Analysis.id
    ).filter(
        Analysis.user_id == user.id,
        AssessmentAttempt.status == "submitted"
    ).order_by(
        AssessmentAttempt.submitted_at.desc(),
        AssessmentAttempt.created_at.desc()
    ).all()

    total_assessments = len(attempts)

    # Find the latest submitted assessment.
    latest = attempts[0] if attempts else None

    readiness_score = None

    if latest and latest.results:
        readiness_score = latest.results.get("score")

    # Count unique analyses that have at least one submitted assessment.
    assessed_analysis_ids = {
        attempt.analysis_id
        for attempt in attempts
    }

    assessed_analyses = len(assessed_analysis_ids)

    # Progress represents assessment coverage across resume analyses.
    progress_percent = (
        round((assessed_analyses / total_analyses) * 100)
        if total_analyses > 0
        else 0
    )

    return {
        "total_analyses": total_analyses,
        "total_assessments": total_assessments,
        "readiness_score": readiness_score,
        "assessed_analyses": assessed_analyses,
        "progress_percent": progress_percent,
        "latest_assessment": {
            "attempt_id": latest.id,
            "analysis_id": latest.analysis_id,
            "attempt_number": latest.attempt_number,
            "submitted_at": (
                latest.submitted_at.isoformat()
                if latest.submitted_at else None
            )
        } if latest else None
    }


@router.get("")
def list_analyses(
    db: Session = Depends(get_db),
    user=Depends(current_user)
):
    rows = db.query(Analysis).filter(
        Analysis.user_id == user.id
    ).order_by(
        Analysis.created_at.desc()
    ).all()

    return [
        {
            "id": r.id,
            "mode": r.mode,
            "target_role": r.target_role,
            "detected_role": r.detected_role,
            "created_at": r.created_at.isoformat()
        }
        for r in rows
    ]


@router.get("/{analysis_id}")
def get_analysis(
    analysis_id: int,
    db: Session = Depends(get_db),
    user=Depends(current_user)
):
    row = db.query(Analysis).filter(
        Analysis.id == analysis_id,
        Analysis.user_id == user.id
    ).first()

    if not row:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found"
        )

    return {
        "id": row.id,
        "mode": row.mode,
        "target_role": row.target_role,
        "detected_role": row.detected_role,
        "profile": row.profile,
        "requirements": row.requirements
    }
=======
router = APIRouter(prefix="/api/analyses", tags=["Resume and Analysis"])

@router.post("")
def create_analysis(payload: AnalysisRequest, db: Session = Depends(get_db), user=Depends(current_user)):
    if payload.mode == "target" and not payload.target_role.strip():
        raise HTTPException(status_code=422, detail="Target role is required in Target Job Analysis mode")
    if not payload.resume_text.strip():
        raise HTTPException(status_code=422, detail="Resume text is required")
    output = run_analysis(payload.resume_text, payload.target_role, payload.job_description, payload.mode)
    row = Analysis(user_id=user.id, mode=payload.mode, target_role=payload.target_role,
                   detected_role=output["requirements"]["detected_role"], resume_text=payload.resume_text,
                   profile=output["profile"], requirements=output["requirements"])
    db.add(row); db.commit(); db.refresh(row)
    return {"id":row.id, **output}

@router.post("/upload")
async def upload_resume(file: UploadFile = File(...), target_role: str = Form(""),
                        mode: str = Form("target"), job_description: str = Form(""),
                        db: Session = Depends(get_db), user=Depends(current_user)):
    content = await file.read()
    try:
        text = extract_text(file.filename or "resume.txt", content)
    except ValueError as exc:
        raise HTTPException(status_code=415, detail=str(exc))
    if not text.strip():
        raise HTTPException(status_code=422, detail="No readable text found in the uploaded resume")
    if mode == "target" and not target_role.strip():
        raise HTTPException(status_code=422, detail="Target role is required in Target Job Analysis mode")
    output = run_analysis(text, target_role, job_description, mode)
    row = Analysis(user_id=user.id, mode=mode, target_role=target_role,
                   detected_role=output["requirements"]["detected_role"], resume_filename=file.filename or "",
                   resume_text=text, profile=output["profile"], requirements=output["requirements"])
    db.add(row); db.commit(); db.refresh(row)
    return {"id":row.id, **output}

@router.get("")
def list_analyses(db: Session = Depends(get_db), user=Depends(current_user)):
    rows = db.query(Analysis).filter(Analysis.user_id == user.id).order_by(Analysis.created_at.desc()).all()
    return [{"id":r.id,"mode":r.mode,"target_role":r.target_role,"detected_role":r.detected_role,
             "created_at":r.created_at.isoformat()} for r in rows]

@router.get("/{analysis_id}")
def get_analysis(analysis_id: int, db: Session = Depends(get_db), user=Depends(current_user)):
    row = db.query(Analysis).filter(Analysis.id == analysis_id, Analysis.user_id == user.id).first()
    if not row: raise HTTPException(status_code=404, detail="Analysis not found")
    return {"id":row.id,"mode":row.mode,"target_role":row.target_role,"detected_role":row.detected_role,
            "profile":row.profile,"requirements":row.requirements}
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
