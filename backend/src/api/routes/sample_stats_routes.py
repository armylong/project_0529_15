from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from ...db import get_db
from ...schemas.schemas import (
    SampleStatisticsCreate,
    SampleStatisticsUpdate,
    SampleStatisticsDetail
)
from ...repositories.sample_stats_repository import SampleStatsRepository

router = APIRouter(prefix="/sample-stats", tags=["样本统计"])

@router.get("", response_model=List[SampleStatisticsDetail])
def get_sample_stats(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    repo = SampleStatsRepository(db)
    return repo.get_all(skip, limit)

@router.get("/{stats_id}", response_model=SampleStatisticsDetail)
def get_sample_stats_by_id(
    stats_id: int,
    db: Session = Depends(get_db)
):
    repo = SampleStatsRepository(db)
    stats = repo.get_by_id(stats_id)
    if not stats:
        raise HTTPException(status_code=404, detail="样本统计不存在")
    return stats

@router.get("/version/{version_id}", response_model=List[SampleStatisticsDetail])
def get_sample_stats_by_version(
    version_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    repo = SampleStatsRepository(db)
    return repo.get_by_version_id(version_id, skip, limit)

@router.post("", response_model=SampleStatisticsDetail, status_code=201)
def create_sample_stats(
    stats_data: SampleStatisticsCreate,
    db: Session = Depends(get_db)
):
    from ...models.models import SampleStatistics
    repo = SampleStatsRepository(db)
    stats = SampleStatistics(
        version_id=stats_data.version_id,
        group_name=stats_data.group_name,
        sample_size=stats_data.sample_size,
        exposure_count=stats_data.exposure_count,
        conversion_count=stats_data.conversion_count,
        conversion_rate=stats_data.conversion_rate,
        mean_value=stats_data.mean_value,
        std_value=stats_data.std_value
    )
    return repo.create(stats)

@router.put("/{stats_id}", response_model=SampleStatisticsDetail)
def update_sample_stats(
    stats_id: int,
    stats_data: SampleStatisticsUpdate,
    db: Session = Depends(get_db)
):
    repo = SampleStatsRepository(db)
    stats = repo.get_by_id(stats_id)
    if not stats:
        raise HTTPException(status_code=404, detail="样本统计不存在")

    update_data = stats_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        if value is not None:
            setattr(stats, key, value)
    return repo.update(stats)

@router.delete("/{stats_id}", status_code=204)
def delete_sample_stats(
    stats_id: int,
    db: Session = Depends(get_db)
):
    repo = SampleStatsRepository(db)
    success = repo.delete(stats_id)
    if not success:
        raise HTTPException(status_code=404, detail="样本统计不存在")
