from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.models import MetricDefinition, MetricType
from ..schemas.schemas import MetricDefinitionCreate, MetricDefinitionUpdate
from ..repositories.metric_repository import MetricRepository

class MetricService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = MetricRepository(db)

    def get_all_metrics(self, skip: int = 0, limit: int = 100) -> List[MetricDefinition]:
        return self.repository.get_all(skip, limit)

    def get_metric_by_id(self, metric_id: int) -> Optional[MetricDefinition]:
        return self.repository.get_by_id(metric_id)

    def get_metrics_by_version_id(self, version_id: int, skip: int = 0, limit: int = 100) -> List[MetricDefinition]:
        return self.repository.get_by_version_id(version_id, skip, limit)

    def get_metrics_by_experiment_id(self, experiment_id: int, skip: int = 0, limit: int = 100) -> List[MetricDefinition]:
        return self.repository.get_by_experiment_id(experiment_id, skip, limit)

    def get_core_metrics(self, skip: int = 0, limit: int = 100) -> List[MetricDefinition]:
        return self.repository.get_by_type(MetricType.CORE, skip, limit)

    def get_guardrail_metrics(self, skip: int = 0, limit: int = 100) -> List[MetricDefinition]:
        return self.repository.get_by_type(MetricType.GUARDRAIL, skip, limit)

    def create_metric(self, metric_data: MetricDefinitionCreate) -> MetricDefinition:
        metric = MetricDefinition(
            version_id=metric_data.version_id,
            name=metric_data.name,
            code=metric_data.code,
            metric_type=metric_data.metric_type,
            direction=metric_data.direction,
            formula=metric_data.formula,
            aggregation_method=metric_data.aggregation_method,
            description=metric_data.description,
            baseline_value=metric_data.baseline_value,
            expected_change=metric_data.expected_change
        )
        return self.repository.create(metric)

    def update_metric(self, metric_id: int, metric_data: MetricDefinitionUpdate) -> Optional[MetricDefinition]:
        metric = self.repository.get_by_id(metric_id)
        if not metric:
            return None

        update_data = metric_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            if value is not None:
                setattr(metric, key, value)

        return self.repository.update(metric)

    def delete_metric(self, metric_id: int) -> bool:
        return self.repository.delete(metric_id)
