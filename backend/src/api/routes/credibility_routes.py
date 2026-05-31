from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ...db import get_db
from ...schemas.schemas import CredibilityScoreResponse
from ...services.credibility_service import CredibilityService

router = APIRouter(prefix="/credibility", tags=["可信度评分"])

@router.get("/{experiment_id}", response_model=CredibilityScoreResponse)
def get_credibility_score(
    experiment_id: int,
    db: Session = Depends(get_db)
):
    service = CredibilityService(db)
    result = service.calculate_credibility(experiment_id)
    if result.score == 0.0 and result.factors == {}:
        raise HTTPException(status_code=404, detail="实验不存在")
    return result
