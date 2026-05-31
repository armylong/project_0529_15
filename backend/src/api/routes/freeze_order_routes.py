from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from ...db import get_db
from ...schemas.schemas import FreezeOrderCreate, FreezeOrderUpdate, FreezeOrderDetail
from ...services.freeze_order_service import FreezeOrderService

router = APIRouter(prefix="/freeze-orders", tags=["冻结结论"])

@router.get("", response_model=List[FreezeOrderDetail])
def get_freeze_orders(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    service = FreezeOrderService(db)
    return service.get_all_orders(skip, limit)

@router.get("/pending", response_model=List[FreezeOrderDetail])
def get_pending_freeze_orders(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    service = FreezeOrderService(db)
    return service.get_pending_orders(skip, limit)

@router.get("/{order_id}", response_model=FreezeOrderDetail)
def get_freeze_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    service = FreezeOrderService(db)
    order = service.get_order_by_id(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="冻结单不存在")
    return order

@router.get("/experiment/{experiment_id}", response_model=List[FreezeOrderDetail])
def get_freeze_orders_by_experiment(
    experiment_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    service = FreezeOrderService(db)
    return service.get_orders_by_experiment_id(experiment_id, skip, limit)

@router.post("", response_model=FreezeOrderDetail, status_code=201)
def create_freeze_order(
    order_data: FreezeOrderCreate,
    db: Session = Depends(get_db)
):
    service = FreezeOrderService(db)
    order = service.create_freeze_order(order_data)
    if not order:
        raise HTTPException(status_code=400, detail="无法创建冻结单，实验可能已冻结或不存在")
    return order

@router.put("/{order_id}", response_model=FreezeOrderDetail)
def update_freeze_order(
    order_id: int,
    order_data: FreezeOrderUpdate,
    db: Session = Depends(get_db)
):
    service = FreezeOrderService(db)
    order = service.update_order(order_id, order_data)
    if not order:
        raise HTTPException(status_code=404, detail="冻结单不存在或已审批无法修改")
    return order

@router.post("/{order_id}/approve", response_model=FreezeOrderDetail)
def approve_freeze_order(
    order_id: int,
    approved_by: str,
    db: Session = Depends(get_db)
):
    service = FreezeOrderService(db)
    order = service.approve_order(order_id, approved_by)
    if not order:
        raise HTTPException(status_code=404, detail="冻结单不存在")
    return order

@router.post("/{order_id}/reject", response_model=FreezeOrderDetail)
def reject_freeze_order(
    order_id: int,
    approved_by: str,
    note: str = None,
    db: Session = Depends(get_db)
):
    service = FreezeOrderService(db)
    order = service.reject_order(order_id, approved_by, note)
    if not order:
        raise HTTPException(status_code=404, detail="冻结单不存在")
    return order

@router.post("/{order_id}/note", response_model=FreezeOrderDetail)
def add_note_to_freeze_order(
    order_id: int,
    note: str,
    db: Session = Depends(get_db)
):
    service = FreezeOrderService(db)
    order = service.add_note_to_frozen_order(order_id, note)
    if not order:
        raise HTTPException(status_code=400, detail="只能向已冻结的结论追加备注")
    return order

@router.delete("/{order_id}", status_code=204)
def delete_freeze_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    service = FreezeOrderService(db)
    success = service.delete_order(order_id)
    if not success:
        raise HTTPException(status_code=404, detail="冻结单不存在")
