from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.models import ExperimentVersion

class VersionRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[ExperimentVersion]:
        return self.db.query(ExperimentVersion).offset(skip).limit(limit).all()

    def get_by_id(self, version_id: int) -> Optional[ExperimentVersion]:
        return self.db.query(ExperimentVersion).filter(ExperimentVersion.id == version_id).first()

    def get_by_experiment_id(self, experiment_id: int, skip: int = 0, limit: int = 100) -> List[ExperimentVersion]:
        return self.db.query(ExperimentVersion).filter(
            ExperimentVersion.experiment_id == experiment_id
        ).offset(skip).limit(limit).all()

    def create(self, version: ExperimentVersion) -> ExperimentVersion:
        self.db.add(version)
        self.db.commit()
        self.db.refresh(version)
        return version

    def update(self, version: ExperimentVersion) -> ExperimentVersion:
        self.db.commit()
        self.db.refresh(version)
        return version

    def delete(self, version_id: int) -> bool:
        version = self.get_by_id(version_id)
        if version:
            self.db.delete(version)
            self.db.commit()
            return True
        return False
