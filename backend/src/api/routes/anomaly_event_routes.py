from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from ...db import get_db
from ...schemas.schemas import AnomalyEventCreate, AnomalyEventUpdate, AnomalyEventDetail
from ...services.anomaly_event_service import AnomalyEventService

router = APIRouter(prefix="/anomaly-events", tags=["异常事件"])

@router.get("", response_model=List[AnomalyEventDetail])
def get_anomaly_events(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    service = AnomalyEventService(db)
    return service.get_all_events(skip, limit)

@router.get("/unresolved", response_model=List[AnomalyEventDetail])
def get_unresolved_anomaly_events(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    service = AnomalyEventService(db)
    return service.get_unresolved_events(skip, limit)

@router.get("/{event_id}", response_model=AnomalyEventDetail)
def get_anomaly_event(
    event_id: int,
    db: Session = Depends(get_db)
):
    service = AnomalyEventService(db)
    event = service.get_event_by_id(event_id)
    if not event:
        raise HTTPException(status_code=404, detail="异常事件不存在")
    return event

@router.get("/experiment/{experiment_id}", response_model=List[AnomalyEventDetail])
def get_anomaly_events_by_experiment(
    experiment_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    service = AnomalyEventService(db)
    return service.get_events_by_experiment_id(experiment_id, skip, limit)

@router.get("/metric/{metric_id}", response_model=List[AnomalyEventDetail])
def get_anomaly_events_by_metric(
    metric_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    service = AnomalyEventService(db)
    return service.get_events_by_metric_id(metric_id, skip, limit)

@router.post("", response_model=AnomalyEventDetail, status_code=201)
def create_anomaly_event(
    event_data: AnomalyEventCreate,
    db: Session = Depends(get_db)
):
    service = AnomalyEventService(db)
    return service.create_event(event_data)

@router.put("/{event_id}", response_model=AnomalyEventDetail)
def update_anomaly_event(
    event_id: int,
    event_data: AnomalyEventUpdate,
    db: Session = Depends(get_db)
):
    service = AnomalyEventService(db)
    event = service.update_event(event_id, event_data)
    if not event:
        raise HTTPException(status_code=404, detail="异常事件不存在")
    return event

@router.post("/{event_id}/resolve", response_model=AnomalyEventDetail)
def resolve_anomaly_event(
    event_id: int,
    resolution_note: str = None,
    db: Session = Depends(get_db)
):
    service = AnomalyEventService(db)
    event = service.resolve_event(event_id, resolution_note)
    if not event:
        raise HTTPException(status_code=404, detail="异常事件不存在")
    return event

@router.delete("/{event_id}", status_code=204)
def delete_anomaly_event(
    event_id: int,
    db: Session = Depends(get_db)
):
    service = AnomalyEventService(db)
    success = service.delete_event(event_id)
    if not success:
        raise HTTPException(status_code=404, detail="异常事件不存在")
