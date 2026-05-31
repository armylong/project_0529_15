from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.models import AnomalyEvent

class AnomalyEventRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[AnomalyEvent]:
        return self.db.query(AnomalyEvent).offset(skip).limit(limit).all()

    def get_by_id(self, event_id: int) -> Optional[AnomalyEvent]:
        return self.db.query(AnomalyEvent).filter(AnomalyEvent.id == event_id).first()

    def get_by_experiment_id(self, experiment_id: int, skip: int = 0, limit: int = 100) -> List[AnomalyEvent]:
        return self.db.query(AnomalyEvent).filter(
            AnomalyEvent.experiment_id == experiment_id
        ).offset(skip).limit(limit).all()

    def get_by_metric_id(self, metric_id: int, skip: int = 0, limit: int = 100) -> List[AnomalyEvent]:
        return self.db.query(AnomalyEvent).filter(
            AnomalyEvent.metric_id == metric_id
        ).offset(skip).limit(limit).all()

    def get_unresolved(self, skip: int = 0, limit: int = 100) -> List[AnomalyEvent]:
        return self.db.query(AnomalyEvent).filter(
            AnomalyEvent.is_resolved == False
        ).offset(skip).limit(limit).all()

    def count_unresolved(self) -> int:
        return self.db.query(AnomalyEvent).filter(AnomalyEvent.is_resolved == False).count()

    def create(self, event: AnomalyEvent) -> AnomalyEvent:
        self.db.add(event)
        self.db.commit()
        self.db.refresh(event)
        return event

    def update(self, event: AnomalyEvent) -> AnomalyEvent:
        self.db.commit()
        self.db.refresh(event)
        return event

    def delete(self, event_id: int) -> bool:
        event = self.get_by_id(event_id)
        if event:
            self.db.delete(event)
            self.db.commit()
            return True
        return False
