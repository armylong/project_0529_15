from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from ...db import get_db
from ...schemas.schemas import (
    ExperimentCreate,
    ExperimentUpdate,
    ExperimentListItem,
    ExperimentDetail,
    ExperimentWithVersions,
    ExperimentStatus
)
from ...services.experiment_service import ExperimentService

router = APIRouter(prefix="/experiments", tags=["实验管理"])

@router.get("", response_model=List[ExperimentListItem])
def get_experiments(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    status: Optional[ExperimentStatus] = None,
    db: Session = Depends(get_db)
):
    service = ExperimentService(db)
    if status:
        return service.get_experiments_by_status(status, skip, limit)
    return service.get_all_experiments(skip, limit)

@router.get("/pending-review", response_model=List[ExperimentListItem])
def get_pending_review_experiments(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    service = ExperimentService(db)
    return service.get_pending_review_experiments(skip, limit)

@router.get("/{experiment_id}", response_model=ExperimentDetail)
def get_experiment(
    experiment_id: int,
    db: Session = Depends(get_db)
):
    service = ExperimentService(db)
    experiment = service.get_experiment_by_id(experiment_id)
    if not experiment:
        raise HTTPException(status_code=404, detail="实验不存在")
    return experiment

@router.post("", response_model=ExperimentDetail, status_code=201)
def create_experiment(
    experiment_data: ExperimentCreate,
    db: Session = Depends(get_db)
):
    service = ExperimentService(db)
    return service.create_experiment(experiment_data)

@router.put("/{experiment_id}", response_model=ExperimentDetail)
def update_experiment(
    experiment_id: int,
    experiment_data: ExperimentUpdate,
    db: Session = Depends(get_db)
):
    service = ExperimentService(db)
    experiment = service.update_experiment(experiment_id, experiment_data)
    if not experiment:
        raise HTTPException(status_code=404, detail="实验不存在")
    return experiment

@router.patch("/{experiment_id}/status", response_model=ExperimentDetail)
def update_experiment_status(
    experiment_id: int,
    status: ExperimentStatus,
    db: Session = Depends(get_db)
):
    service = ExperimentService(db)
    experiment = service.update_experiment_status(experiment_id, status)
    if not experiment:
        raise HTTPException(status_code=404, detail="实验不存在")
    return experiment

@router.delete("/{experiment_id}", status_code=204)
def delete_experiment(
    experiment_id: int,
    db: Session = Depends(get_db)
):
    service = ExperimentService(db)
    success = service.delete_experiment(experiment_id)
    if not success:
        raise HTTPException(status_code=404, detail="实验不存在")
