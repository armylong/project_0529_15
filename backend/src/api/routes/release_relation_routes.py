from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ...db import get_db
from ...schemas.schemas import ReleaseRelationCreate, ReleaseRelationBase
from ...services.release_relation_service import ReleaseRelationService

router = APIRouter(prefix="/release-relations", tags=["发布关联"])

@router.get("")
def get_release_relations(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    service = ReleaseRelationService(db)
    return service.get_all_relations(skip, limit)

@router.get("/{relation_id}")
def get_release_relation(
    relation_id: int,
    db: Session = Depends(get_db)
):
    service = ReleaseRelationService(db)
    relation = service.get_relation_by_id(relation_id)
    if not relation:
        raise HTTPException(status_code=404, detail="发布关联记录不存在")
    return relation

@router.get("/freeze-order/{freeze_order_id}")
def get_release_relations_by_freeze_order(
    freeze_order_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    service = ReleaseRelationService(db)
    return service.get_relations_by_freeze_order_id(freeze_order_id, skip, limit)

@router.post("")
def create_release_relation(
    relation_data: ReleaseRelationCreate,
    db: Session = Depends(get_db)
):
    service = ReleaseRelationService(db)
    relation = service.create_relation(relation_data)
    if not relation:
        raise HTTPException(status_code=400, detail="只能为已审批的冻结单创建发布关联")
    return relation

@router.delete("/{relation_id}", status_code=204)
def delete_release_relation(
    relation_id: int,
    db: Session = Depends(get_db)
):
    service = ReleaseRelationService(db)
    success = service.delete_relation(relation_id)
    if not success:
        raise HTTPException(status_code=404, detail="发布关联记录不存在")
