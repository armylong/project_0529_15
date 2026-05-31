from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ...db import get_db
from ...schemas.schemas import StatisticsResponse
from ...services.statistics_service import StatisticsService

router = APIRouter(prefix="/statistics", tags=["统计汇总"])

@router.get("", response_model=StatisticsResponse)
def get_statistics(
    db: Session = Depends(get_db)
):
    service = StatisticsService(db)
    return service.get_statistics()
