from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from ...db import get_db
from ...schemas.schemas import (
    ExperimentVersionCreate,
    ExperimentVersionUpdate,
    VersionWithMetrics
)
from ...services.version_service import VersionService

router = APIRouter(prefix="/versions", tags=["实验版本"])

@router.get("", response_model=List[VersionWithMetrics])
def get_versions(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    service = VersionService(db)
    return service.get_all_versions(skip, limit)

@router.get("/{version_id}", response_model=VersionWithMetrics)
def get_version(
    version_id: int,
    db: Session = Depends(get_db)
):
    service = VersionService(db)
    version = service.get_version_by_id(version_id)
    if not version:
        raise HTTPException(status_code=404, detail="版本不存在")
    return version

@router.get("/experiment/{experiment_id}", response_model=List[VersionWithMetrics])
def get_versions_by_experiment(
    experiment_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    service = VersionService(db)
    return service.get_versions_by_experiment_id(experiment_id, skip, limit)

@router.post("", response_model=VersionWithMetrics, status_code=201)
def create_version(
    version_data: ExperimentVersionCreate,
    db: Session = Depends(get_db)
):
    service = VersionService(db)
    return service.create_version(version_data)

@router.put("/{version_id}", response_model=VersionWithMetrics)
def update_version(
    version_id: int,
    version_data: ExperimentVersionUpdate,
    db: Session = Depends(get_db)
):
    service = VersionService(db)
    version = service.update_version(version_id, version_data)
    if not version:
        raise HTTPException(status_code=404, detail="版本不存在")
    return version

@router.delete("/{version_id}", status_code=204)
def delete_version(
    version_id: int,
    db: Session = Depends(get_db)
):
    service = VersionService(db)
    success = service.delete_version(version_id)
    if not success:
        raise HTTPException(status_code=404, detail="版本不存在")
