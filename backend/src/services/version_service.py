from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.models import ExperimentVersion
from ..schemas.schemas import ExperimentVersionCreate, ExperimentVersionUpdate
from ..repositories.version_repository import VersionRepository

class VersionService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = VersionRepository(db)

    def get_all_versions(self, skip: int = 0, limit: int = 100) -> List[ExperimentVersion]:
        return self.repository.get_all(skip, limit)

    def get_version_by_id(self, version_id: int) -> Optional[ExperimentVersion]:
        return self.repository.get_by_id(version_id)

    def get_versions_by_experiment_id(self, experiment_id: int, skip: int = 0, limit: int = 100) -> List[ExperimentVersion]:
        return self.repository.get_by_experiment_id(experiment_id, skip, limit)

    def create_version(self, version_data: ExperimentVersionCreate) -> ExperimentVersion:
        version = ExperimentVersion(
            experiment_id=version_data.experiment_id,
            version_number=version_data.version_number,
            description=version_data.description,
            hypothesis=version_data.hypothesis,
            control_group_ratio=version_data.control_group_ratio,
            treatment_group_ratio=version_data.treatment_group_ratio,
            min_sample_size=version_data.min_sample_size,
            actual_sample_size=version_data.actual_sample_size,
            observation_days=version_data.observation_days
        )
        return self.repository.create(version)

    def update_version(self, version_id: int, version_data: ExperimentVersionUpdate) -> Optional[ExperimentVersion]:
        version = self.repository.get_by_id(version_id)
        if not version:
            return None

        update_data = version_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            if value is not None:
                setattr(version, key, value)

        return self.repository.update(version)

    def delete_version(self, version_id: int) -> bool:
        return self.repository.delete(version_id)
