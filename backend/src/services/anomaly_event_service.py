from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.models import AnomalyEvent
from ..schemas.schemas import AnomalyEventCreate, AnomalyEventUpdate
from ..repositories.anomaly_event_repository import AnomalyEventRepository

class AnomalyEventService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = AnomalyEventRepository(db)

    def get_all_events(self, skip: int = 0, limit: int = 100) -> List[AnomalyEvent]:
        return self.repository.get_all(skip, limit)

    def get_event_by_id(self, event_id: int) -> Optional[AnomalyEvent]:
        return self.repository.get_by_id(event_id)

    def get_events_by_experiment_id(self, experiment_id: int, skip: int = 0, limit: int = 100) -> List[AnomalyEvent]:
        return self.repository.get_by_experiment_id(experiment_id, skip, limit)

    def get_events_by_metric_id(self, metric_id: int, skip: int = 0, limit: int = 100) -> List[AnomalyEvent]:
        return self.repository.get_by_metric_id(metric_id, skip, limit)

    def get_unresolved_events(self, skip: int = 0, limit: int = 100) -> List[AnomalyEvent]:
        return self.repository.get_unresolved(skip, limit)

    def count_unresolved_events(self) -> int:
        return self.repository.count_unresolved()

    def create_event(self, event_data: AnomalyEventCreate) -> AnomalyEvent:
        event = AnomalyEvent(
            metric_id=event_data.metric_id,
            experiment_id=event_data.experiment_id,
            anomaly_type=event_data.anomaly_type,
            description=event_data.description,
            severity=event_data.severity,
            is_resolved=event_data.is_resolved,
            resolution_note=event_data.resolution_note
        )
        return self.repository.create(event)

    def update_event(self, event_id: int, event_data: AnomalyEventUpdate) -> Optional[AnomalyEvent]:
        event = self.repository.get_by_id(event_id)
        if not event:
            return None

        update_data = event_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            if value is not None:
                setattr(event, key, value)

        return self.repository.update(event)

    def resolve_event(self, event_id: int, resolution_note: str = None) -> Optional[AnomalyEvent]:
        event = self.repository.get_by_id(event_id)
        if not event:
            return None
        event.is_resolved = True
        if resolution_note:
            event.resolution_note = resolution_note
        from datetime import datetime
        event.resolved_at = datetime.utcnow()
        return self.repository.update(event)

    def delete_event(self, event_id: int) -> bool:
        return self.repository.delete(event_id)
