from sqlalchemy.orm import Session
from ..schemas.schemas import StatisticsResponse
from ..repositories.experiment_repository import ExperimentRepository
from ..repositories.anomaly_event_repository import AnomalyEventRepository
from ..models.models import ExperimentStatus, FreezeStatus

class StatisticsService:
    def __init__(self, db: Session):
        self.db = db
        self.experiment_repo = ExperimentRepository(db)
        self.anomaly_repo = AnomalyEventRepository(db)

    def get_statistics(self) -> StatisticsResponse:
        total_experiments = self.experiment_repo.count()

        pending_review = sum([
            self.experiment_repo.count_by_status(ExperimentStatus.COMPLETED),
            self.experiment_repo.count_by_status(ExperimentStatus.STOPPED_EARLY)
        ])

        frozen = self.experiment_repo.count_by_status(ExperimentStatus.FROZEN)
        released = self.experiment_repo.count_by_status(ExperimentStatus.RELEASED)
        early_stop_count = self.experiment_repo.count_by_status(ExperimentStatus.STOPPED_EARLY)

        anomaly_count = self.anomaly_repo.count_unresolved()

        from ..repositories.freeze_order_repository import FreezeOrderRepository
        freeze_repo = FreezeOrderRepository(self.db)
        approved_orders = freeze_repo.get_by_status(FreezeStatus.APPROVED)
        credibility_scores = [o.credibility_score for o in approved_orders if o.credibility_score]
        avg_credibility = sum(credibility_scores) / len(credibility_scores) if credibility_scores else 0.0

        return StatisticsResponse(
            total_experiments=total_experiments,
            pending_review=pending_review,
            frozen=frozen,
            released=released,
            early_stop_count=early_stop_count,
            anomaly_events_count=anomaly_count,
            avg_credibility_score=round(avg_credibility, 2)
        )
