from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.models import Experiment, ExperimentStatus, ExperimentVersion
from ..schemas.schemas import ExperimentCreate, ExperimentUpdate
from ..repositories.experiment_repository import ExperimentRepository

class ExperimentService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = ExperimentRepository(db)

    def get_all_experiments(self, skip: int = 0, limit: int = 100) -> List[Experiment]:
        return self.repository.get_all(skip, limit)

    def get_experiment_by_id(self, experiment_id: int) -> Optional[Experiment]:
        return self.repository.get_by_id(experiment_id)

    def get_experiments_by_status(self, status: ExperimentStatus, skip: int = 0, limit: int = 100) -> List[Experiment]:
        return self.repository.get_by_status(status, skip, limit)

    def get_pending_review_experiments(self, skip: int = 0, limit: int = 100) -> List[Experiment]:
        return self.repository.get_pending_review(skip, limit)

    def create_experiment(self, experiment_data: ExperimentCreate) -> Experiment:
        experiment = Experiment(
            name=experiment_data.name,
            description=experiment_data.description,
            owner=experiment_data.owner,
            team=experiment_data.team,
            tags=experiment_data.tags,
            start_date=experiment_data.start_date,
            end_date=experiment_data.end_date,
            planned_duration_days=experiment_data.planned_duration_days,
            is_early_stop=experiment_data.is_early_stop,
            early_stop_reason=experiment_data.early_stop_reason,
            status=ExperimentStatus.DRAFT
        )
        return self.repository.create(experiment)

    def update_experiment(self, experiment_id: int, experiment_data: ExperimentUpdate) -> Optional[Experiment]:
        experiment = self.repository.get_by_id(experiment_id)
        if not experiment:
            return None

        update_data = experiment_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            if value is not None:
                setattr(experiment, key, value)

        return self.repository.update(experiment)

    def delete_experiment(self, experiment_id: int) -> bool:
        return self.repository.delete(experiment_id)

    def update_experiment_status(self, experiment_id: int, status: ExperimentStatus) -> Optional[Experiment]:
        experiment = self.repository.get_by_id(experiment_id)
        if not experiment:
            return None
        experiment.status = status
        return self.repository.update(experiment)

    def get_experiment_count(self) -> int:
        return self.repository.count()

    def get_experiment_count_by_status(self, status: ExperimentStatus) -> int:
        return self.repository.count_by_status(status)
