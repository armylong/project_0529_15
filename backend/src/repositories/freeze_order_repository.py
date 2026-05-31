from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.models import FreezeOrder, FreezeStatus
from datetime import datetime

class FreezeOrderRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[FreezeOrder]:
        return self.db.query(FreezeOrder).offset(skip).limit(limit).all()

    def get_by_id(self, order_id: int) -> Optional[FreezeOrder]:
        return self.db.query(FreezeOrder).filter(FreezeOrder.id == order_id).first()

    def get_by_experiment_id(self, experiment_id: int, skip: int = 0, limit: int = 100) -> List[FreezeOrder]:
        return self.db.query(FreezeOrder).filter(
            FreezeOrder.experiment_id == experiment_id
        ).offset(skip).limit(limit).all()

    def get_by_status(self, status: FreezeStatus, skip: int = 0, limit: int = 100) -> List[FreezeOrder]:
        return self.db.query(FreezeOrder).filter(FreezeOrder.status == status).offset(skip).limit(limit).all()

    def get_pending(self, skip: int = 0, limit: int = 100) -> List[FreezeOrder]:
        return self.get_by_status(FreezeStatus.PENDING, skip, limit)

    def create(self, order: FreezeOrder) -> FreezeOrder:
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        return order

    def update(self, order: FreezeOrder) -> FreezeOrder:
        self.db.commit()
        self.db.refresh(order)
        return order

    def delete(self, order_id: int) -> bool:
        order = self.get_by_id(order_id)
        if order:
            self.db.delete(order)
            self.db.commit()
            return True
        return False

    def approve(self, order_id: int, approved_by: str) -> Optional[FreezeOrder]:
        order = self.get_by_id(order_id)
        if order:
            order.status = FreezeStatus.APPROVED
            order.approved_by = approved_by
            order.frozen_at = datetime.utcnow()
            return self.update(order)
        return None

    def reject(self, order_id: int, approved_by: str, note: str = None) -> Optional[FreezeOrder]:
        order = self.get_by_id(order_id)
        if order:
            order.status = FreezeStatus.REJECTED
            order.approved_by = approved_by
            if note:
                order.freeze_note = note
            return self.update(order)
        return None
