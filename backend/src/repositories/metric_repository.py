from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.models import MetricDefinition, MetricType

class MetricRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[MetricDefinition]:
        return self.db.query(MetricDefinition).offset(skip).limit(limit).all()

    def get_by_id(self, metric_id: int) -> Optional[MetricDefinition]:
        return self.db.query(MetricDefinition).filter(MetricDefinition.id == metric_id).first()

    def get_by_version_id(self, version_id: int, skip: int = 0, limit: int = 100) -> List[MetricDefinition]:
        return self.db.query(MetricDefinition).filter(
            MetricDefinition.version_id == version_id
        ).offset(skip).limit(limit).all()

    def get_by_type(self, metric_type: MetricType, skip: int = 0, limit: int = 100) -> List[MetricDefinition]:
        return self.db.query(MetricDefinition).filter(
            MetricDefinition.metric_type == metric_type
        ).offset(skip).limit(limit).all()

    def get_by_experiment_id(self, experiment_id: int, skip: int = 0, limit: int = 100) -> List[MetricDefinition]:
        return self.db.query(MetricDefinition).join(
            ExperimentVersion, MetricDefinition.version_id == ExperimentVersion.id
        ).filter(
            ExperimentVersion.experiment_id == experiment_id
        ).offset(skip).limit(limit).all()

    def create(self, metric: MetricDefinition) -> MetricDefinition:
        self.db.add(metric)
        self.db.commit()
        self.db.refresh(metric)
        return metric

    def update(self, metric: MetricDefinition) -> MetricDefinition:
        self.db.commit()
        self.db.refresh(metric)
        return metric

    def delete(self, metric_id: int) -> bool:
        metric = self.get_by_id(metric_id)
        if metric:
            self.db.delete(metric)
            self.db.commit()
            return True
        return False

from ..models.models import ExperimentVersion
