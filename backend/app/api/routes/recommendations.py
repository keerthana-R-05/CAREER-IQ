
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.api.deps import current_user
from app.models.entities import Analysis, AssessmentAttempt

from app.agents.career_recommendation import recommend_roles
from app.agents.learning_recommendation import recommend_learning

router = APIRouter(
    prefix="/api/recommendations",
    tags=["Recommendations"]
)


@router.get("/{analysis_id}")
def recommendations(
    analysis_id: int,
    db: Session = Depends(get_db),
    user=Depends(current_user)
):

    analysis = db.query(Analysis).filter(
        Analysis.id == analysis_id,
        Analysis.user_id == user.id
    ).first()

    if not analysis:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found"
        )

    attempts = db.query(AssessmentAttempt).filter(
        AssessmentAttempt.analysis_id == analysis_id,
        AssessmentAttempt.status == "submitted"
    ).order_by(
        AssessmentAttempt.attempt_number.desc()
    ).all()

    latest = attempts[0].results if attempts else None

    career_roles = recommend_roles(
        analysis.profile,
        latest,
        analysis.target_role
    )

    learning = recommend_learning(
        analysis.profile,
        analysis.requirements,
        latest
    )

    return {
        "analysis_id": analysis.id,
        "career_roles": career_roles,
        "learning": learning,
        "assessment_evidence": latest,
        "experience_tier": (
            latest.get("_meta", {}).get("experience_tier")
            if latest else None
        ),
        "assessment_status": (
            "completed" if latest else "not_completed"
        )
    }
