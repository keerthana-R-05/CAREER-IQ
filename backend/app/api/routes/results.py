
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.api.deps import current_user
from app.models.entities import (
    Analysis,
    AssessmentAttempt,
    LanguageAttempt
)
from app.agents.career_recommendation import recommend_roles
from app.agents.learning_recommendation import recommend_learning


router = APIRouter(
    prefix="/api/results",
    tags=["Results"]
)


def get_experience_tier(attempt):
<<<<<<< HEAD
    # The submitted assessment result retains the tier in _meta. Read it first,
    # because the submit endpoint stores the submitted answers separately.
    result = attempt.results or {}
    result_meta = result.get("_meta", {}) if isinstance(result, dict) else {}
    answers = attempt.answers or {}
    answer_meta = answers.get("_meta", {}) if isinstance(answers, dict) else {}

    tier = (
        result_meta.get("experience_tier")
        or answer_meta.get("experience_tier")
        or "fresher"
    )
    if str(tier).strip().lower() in {"1-3", "1–3", "1-3 years", "1–3 years", "experienced"}:
        return "1-3"
=======
    answers = attempt.answers or {}

    if isinstance(answers, dict):
        metadata = answers.get("_meta", {})
        tier = metadata.get("experience_tier", "fresher")

        if tier in {"1-3", "1–3 years", "1-3 years", "experienced"}:
            return "1-3"

    # Fallback for older attempts without saved tier metadata
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
    return "fresher"


@router.get("/{analysis_id}")
def results(
    analysis_id: int,
    db: Session = Depends(get_db),
    user=Depends(current_user)
):
    a = db.query(Analysis).filter(
        Analysis.id == analysis_id,
        Analysis.user_id == user.id
    ).first()

    if not a:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found"
        )

    attempts = db.query(AssessmentAttempt).filter(
        AssessmentAttempt.analysis_id == analysis_id,
        AssessmentAttempt.status == "submitted"
    ).order_by(
        AssessmentAttempt.attempt_number
    ).all()

    langs = db.query(LanguageAttempt).filter(
        LanguageAttempt.analysis_id == analysis_id
    ).order_by(
        LanguageAttempt.created_at.desc()
    ).all()

    latest_attempt = attempts[-1] if attempts else None
    latest = latest_attempt.results if latest_attempt else None

    # Get the experience tier selected when the assessment started
    experience_tier = (
        get_experience_tier(latest_attempt)
        if latest_attempt else None
    )

    lang = langs[0] if langs else None

    roles = recommend_roles(
        a.profile,
        latest,
        a.target_role
    )

    learning = recommend_learning(
        a.profile,
        a.requirements,
        latest
    )

    return {
        "analysis_id": a.id,
        "mode": a.mode,
        "target_role": a.target_role or a.detected_role,
        "detected_role": a.detected_role,

        "profile": a.profile,
        "requirements": a.requirements,

        "assessment": latest,
        "experience_tier": experience_tier,

        "technical_completed": bool(latest),
        "language_completed": bool(lang),

        "language_assessment": {
            "language": lang.language,
            "evaluation": lang.evaluation
        } if lang else None,

        "attempt_history": [
            {
                "attempt": x.attempt_number,
                "score": x.results.get("score"),
                "experience_tier": get_experience_tier(x)
            }
            for x in attempts
        ],

        "career_recommendations": roles,
        "learning": learning,

        "readiness_score": (
            latest.get("score")
            if latest and latest.get("score") is not None
            else None
        ),

        "assessment_completion_percent": (
            latest.get("completion_percent")
            if latest else None
        ),

        "assessment_evaluation_status": (
            latest.get("evaluation_status")
            if latest else "not_started"
        ),

        "readiness_note": (
            latest.get(
                "note",
                "Written responses submitted; proficiency score pending evaluation."
            )
            if latest else
            "Complete the technical assessment to see your results."
        )
    }
