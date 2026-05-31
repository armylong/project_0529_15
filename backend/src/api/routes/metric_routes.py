from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from ...db import get_db
from ...schemas.schemas import (
    MetricDefinitionCreate,
    MetricDefinitionUpdate,
    MetricWithStats,
    MetricType
)
from ...services.metric_service import MetricService

router = APIRouter(prefix="/metrics", tags=["指标定义"])

@router.get("", response_model=List[MetricWithStats])
def get_metrics(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    metric_type: Optional[MetricType] = None,
    db: Session = Depends(get_db)
):
    service = MetricService(db)
    if metric_type == MetricType.CORE:
        return service.get_core_metrics(skip, limit)
    elif metric_type == MetricType.GUARDRAIL:
        return service.get_guardrail_metrics(skip, limit)
    return service.get_all_metrics(skip, limit)

@router.get("/{metric_id}", response_model=MetricWithStats)
def get_metric(
    metric_id: int,
    db: Session = Depends(get_db)
):
    service = MetricService(db)
    metric = service.get_metric_by_id(metric_id)
    if not metric:
        raise HTTPException(status_code=404, detail="指标不存在")
    return metric

@router.get("/version/{version_id}", response_model=List[MetricWithStats])
def get_metrics_by_version(
    version_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    service = MetricService(db)
    return service.get_metrics_by_version_id(version_id, skip, limit)

@router.get("/experiment/{experiment_id}", response_model=List[MetricWithStats])
def get_metrics_by_experiment(
    experiment_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    service = MetricService(db)
    return service.get_metrics_by_experiment_id(experiment_id, skip, limit)

@router.post("", response_model=MetricWithStats, status_code=201)
def create_metric(
    metric_data: MetricDefinitionCreate,
    db: Session = Depends(get_db)
):
    service = MetricService(db)
    return service.create_metric(metric_data)

@router.put("/{metric_id}", response_model=MetricWithStats)
def update_metric(
    metric_id: int,
    metric_data: MetricDefinitionUpdate,
    db: Session = Depends(get_db)
):
    service = MetricService(db)
    metric = service.update_metric(metric_id, metric_data)
    if not metric:
        raise HTTPException(status_code=404, detail="指标不存在")
    return metric

@router.delete("/{metric_id}", status_code=204)
def delete_metric(
    metric_id: int,
    db: Session = Depends(get_db)
):
    service = MetricService(db)
    success = service.delete_metric(metric_id)
    if not success:
        raise HTTPException(status_code=404, detail="指标不存在")
