from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
from ..models.models import FreezeOrder, FreezeStatus, Experiment, ExperimentStatus
from ..schemas.schemas import FreezeOrderCreate, FreezeOrderUpdate
from ..repositories.freeze_order_repository import FreezeOrderRepository
from ..repositories.experiment_repository import ExperimentRepository
from .credibility_service import CredibilityService

class FreezeOrderService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = FreezeOrderRepository(db)
        self.experiment_repo = ExperimentRepository(db)
        self.credibility_service = CredibilityService(db)

    def get_all_orders(self, skip: int = 0, limit: int = 100) -> List[FreezeOrder]:
        return self.repository.get_all(skip, limit)

    def get_order_by_id(self, order_id: int) -> Optional[FreezeOrder]:
        return self.repository.get_by_id(order_id)

    def get_orders_by_experiment_id(self, experiment_id: int, skip: int = 0, limit: int = 100) -> List[FreezeOrder]:
        return self.repository.get_by_experiment_id(experiment_id, skip, limit)

    def get_pending_orders(self, skip: int = 0, limit: int = 100) -> List[FreezeOrder]:
        return self.repository.get_pending(skip, limit)

    def create_freeze_order(self, order_data: FreezeOrderCreate) -> Optional[FreezeOrder]:
        experiment = self.experiment_repo.get_by_id(order_data.experiment_id)
        if not experiment:
            return None

        if experiment.status == ExperimentStatus.FROZEN:
            return None

        credibility_result = self.credibility_service.calculate_credibility(order_data.experiment_id)

        order_number = f"FO-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{order_data.experiment_id}"

        order = FreezeOrder(
            experiment_id=order_data.experiment_id,
            order_number=order_number,
            status=FreezeStatus.PENDING,
            credibility_score=credibility_result.final_score,
            credibility_factors=str(credibility_result.factors),
            sample_achievement_rate=credibility_result.sample_achievement_rate,
            anomaly_count=credibility_result.anomaly_count,
            metric_conflict_flag=self._check_metric_conflict(order_data.experiment_id),
            early_stop_discount=credibility_result.early_stop_discount,
            freeze_reason=order_data.freeze_reason,
            freeze_note=order_data.freeze_note,
            requested_by=order_data.requested_by
        )
        return self.repository.create(order)

    def update_order(self, order_id: int, order_data: FreezeOrderUpdate) -> Optional[FreezeOrder]:
        order = self.repository.get_by_id(order_id)
        if not order:
            return None

        if order.status == FreezeStatus.APPROVED:
            return None

        update_data = order_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            if value is not None:
                setattr(order, key, value)

        return self.repository.update(order)

    def approve_order(self, order_id: int, approved_by: str) -> Optional[FreezeOrder]:
        order = self.repository.approve(order_id, approved_by)
        if order:
            experiment = self.experiment_repo.get_by_id(order.experiment_id)
            if experiment:
                experiment.status = ExperimentStatus.FROZEN
                self.experiment_repo.update(experiment)
        return order

    def reject_order(self, order_id: int, approved_by: str, note: str = None) -> Optional[FreezeOrder]:
        return self.repository.reject(order_id, approved_by, note)

    def add_note_to_frozen_order(self, order_id: int, note: str) -> Optional[FreezeOrder]:
        order = self.repository.get_by_id(order_id)
        if not order or order.status != FreezeStatus.APPROVED:
            return None

        if order.freeze_note:
            order.freeze_note += f"\n[{datetime.utcnow().isoformat()}] {note}"
        else:
            order.freeze_note = f"[{datetime.utcnow().isoformat()}] {note}"

        return self.repository.update(order)

    def delete_order(self, order_id: int) -> bool:
        return self.repository.delete(order_id)

    def _check_metric_conflict(self, experiment_id: int) -> bool:
        from ..repositories.metric_repository import MetricRepository
        metric_repo = MetricRepository(self.db)

        core_metrics = []
        guardrail_metrics = []

        for version in self.experiment_repo.get_by_id(experiment_id).versions:
            for metric in version.metrics:
                if metric.metric_type.value == "core":
                    core_metrics.append(metric)
                elif metric.metric_type.value == "guardrail":
                    guardrail_metrics.append(metric)

        for core in core_metrics:
            for guardrail in guardrail_metrics:
                if core.direction == guardrail.direction:
                    if (core.direction.value == "positive" and
                        ((core.expected_change and guardrail.expected_change and core.expected_change > 0 and guardrail.expected_change < 0) or
                         (core.expected_change and guardrail.expected_change and core.expected_change < 0 and guardrail.expected_change > 0))):
                        return True

        return False
