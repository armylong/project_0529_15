from sqlalchemy.orm import Session
import json
from ..schemas.schemas import CredibilityScoreResponse
from ..repositories.experiment_repository import ExperimentRepository
from ..repositories.anomaly_event_repository import AnomalyEventRepository
from ..config.settings import settings

class CredibilityService:
    def __init__(self, db: Session):
        self.db = db
        self.experiment_repo = ExperimentRepository(db)
        self.anomaly_repo = AnomalyEventRepository(db)

    def calculate_credibility(self, experiment_id: int) -> CredibilityScoreResponse:
        experiment = self.experiment_repo.get_by_id(experiment_id)
        if not experiment:
            return CredibilityScoreResponse(
                score=0.0,
                factors={},
                sample_achievement_rate=0.0,
                anomaly_count=0,
                metric_consistency=0.0,
                observation_days=0,
                early_stop_discount=0.0,
                final_score=0.0
            )

        latest_version = None
        if experiment.versions:
            latest_version = max(experiment.versions, key=lambda v: v.id)

        min_sample_size = latest_version.min_sample_size if latest_version else settings.MIN_SAMPLE_SIZE_THRESHOLD
        actual_sample_size = latest_version.actual_sample_size if latest_version else 0
        observation_days = latest_version.observation_days if latest_version else 0

        sample_achievement_rate = (actual_sample_size / min_sample_size) if min_sample_size > 0 else 0.0
        sample_achievement_rate = min(sample_achievement_rate, 1.0)

        anomaly_count = self.anomaly_repo.count_unresolved()

        metric_consistency = self._calculate_metric_consistency(experiment_id)

        early_stop_discount = 0.0
        if experiment.is_early_stop:
            early_stop_discount = settings.CREDIBILITY_DISCOUNT_EARLY_STOP

        anomaly_discount = anomaly_count * settings.CREDIBILITY_DISCOUNT_ANOMALY
        anomaly_discount = min(anomaly_discount, 0.3)

        base_score = 100.0
        sample_score = sample_achievement_rate * 100 * 0.3
        consistency_score = metric_consistency * 100 * 0.3
        observation_score = min(observation_days / 14.0, 1.0) * 100 * 0.2 if observation_days > 0 else 0

        total_score = sample_score + consistency_score + observation_score
        final_score = total_score - (early_stop_discount * 100) - (anomaly_discount * 100)
        final_score = max(0.0, min(100.0, final_score))

        factors = {
            "sample_achievement_rate": round(sample_achievement_rate, 4),
            "metric_consistency": round(metric_consistency, 4),
            "observation_days": observation_days,
            "anomaly_count": anomaly_count,
            "early_stop": experiment.is_early_stop,
            "base_score": round(base_score, 2),
            "sample_score": round(sample_score, 2),
            "consistency_score": round(consistency_score, 2),
            "observation_score": round(observation_score, 2),
            "early_stop_discount": round(early_stop_discount * 100, 2),
            "anomaly_discount": round(anomaly_discount * 100, 2)
        }

        return CredibilityScoreResponse(
            score=round(final_score, 2),
            factors=factors,
            sample_achievement_rate=round(sample_achievement_rate, 4),
            anomaly_count=anomaly_count,
            metric_consistency=round(metric_consistency, 4),
            observation_days=observation_days,
            early_stop_discount=round(early_stop_discount, 4),
            final_score=round(final_score, 2)
        )

    def _calculate_metric_consistency(self, experiment_id: int) -> float:
        from ..repositories.metric_repository import MetricRepository
        metric_repo = MetricRepository(db=self.db)

        metrics = metric_repo.get_by_experiment_id(experiment_id)

        if not metrics:
            return 1.0

        core_metrics = [m for m in metrics if m.metric_type.value == "core"]
        guardrail_metrics = [m for m in metrics if m.metric_type.value == "guardrail"]

        if not core_metrics or not guardrail_metrics:
            return 1.0

        conflicts = 0
        total_pairs = 0

        for core in core_metrics:
            for guardrail in guardrail_metrics:
                total_pairs += 1
                if core.direction == guardrail.direction:
                    if core.expected_change and guardrail.expected_change:
                        if (core.expected_change > 0 and guardrail.expected_change < 0) or \
                           (core.expected_change < 0 and guardrail.expected_change > 0):
                            conflicts += 1

        if total_pairs == 0:
            return 1.0

        consistency = 1.0 - (conflicts / total_pairs)
        return consistency
