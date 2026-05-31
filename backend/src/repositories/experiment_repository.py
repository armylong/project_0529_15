from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.models import Experiment, ExperimentStatus

class ExperimentRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[Experiment]:
        return self.db.query(Experiment).offset(skip).limit(limit).all()

    def get_by_id(self, experiment_id: int) -> Optional[Experiment]:
        return self.db.query(Experiment).filter(Experiment.id == experiment_id).first()

    def get_by_status(self, status: ExperimentStatus, skip: int = 0, limit: int = 100) -> List[Experiment]:
        return self.db.query(Experiment).filter(Experiment.status == status).offset(skip).limit(limit).all()

    def get_pending_review(self, skip: int = 0, limit: int = 100) -> List[Experiment]:
        statuses = [ExperimentStatus.COMPLETED, ExperimentStatus.STOPPED_EARLY]
        return self.db.query(Experiment).filter(Experiment.status.in_(statuses)).offset(skip).limit(limit).all()

    def create(self, experiment: Experiment) -> Experiment:
        self.db.add(experiment)
        self.db.commit()
        self.db.refresh(experiment)
        return experiment

    def update(self, experiment: Experiment) -> Experiment:
        self.db.commit()
        self.db.refresh(experiment)
        return experiment

    def delete(self, experiment_id: int) -> bool:
        experiment = self.get_by_id(experiment_id)
        if experiment:
            self.db.delete(experiment)
            self.db.commit()
            return True
        return False

    def count(self) -> int:
        return self.db.query(Experiment).count()

    def count_by_status(self, status: ExperimentStatus) -> int:
        return self.db.query(Experiment).filter(Experiment.status == status).count()
