from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.models import ReleaseRelation

class ReleaseRelationRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[ReleaseRelation]:
        return self.db.query(ReleaseRelation).offset(skip).limit(limit).all()

    def get_by_id(self, relation_id: int) -> Optional[ReleaseRelation]:
        return self.db.query(ReleaseRelation).filter(ReleaseRelation.id == relation_id).first()

    def get_by_freeze_order_id(self, freeze_order_id: int, skip: int = 0, limit: int = 100) -> List[ReleaseRelation]:
        return self.db.query(ReleaseRelation).filter(
            ReleaseRelation.freeze_order_id == freeze_order_id
        ).offset(skip).limit(limit).all()

    def create(self, relation: ReleaseRelation) -> ReleaseRelation:
        self.db.add(relation)
        self.db.commit()
        self.db.refresh(relation)
        return relation

    def update(self, relation: ReleaseRelation) -> ReleaseRelation:
        self.db.commit()
        self.db.refresh(relation)
        return relation

    def delete(self, relation_id: int) -> bool:
        relation = self.get_by_id(relation_id)
        if relation:
            self.db.delete(relation)
            self.db.commit()
            return True
        return False
