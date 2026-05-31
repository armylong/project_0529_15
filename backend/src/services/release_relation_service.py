from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.models import ReleaseRelation
from ..schemas.schemas import ReleaseRelationCreate
from ..repositories.release_relation_repository import ReleaseRelationRepository
from ..repositories.freeze_order_repository import FreezeOrderRepository
from ..models.models import FreezeStatus, ExperimentStatus

class ReleaseRelationService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = ReleaseRelationRepository(db)
        self.freeze_order_repo = FreezeOrderRepository(db)

    def get_all_relations(self, skip: int = 0, limit: int = 100) -> List[ReleaseRelation]:
        return self.repository.get_all(skip, limit)

    def get_relation_by_id(self, relation_id: int) -> Optional[ReleaseRelation]:
        return self.repository.get_by_id(relation_id)

    def get_relations_by_freeze_order_id(self, freeze_order_id: int, skip: int = 0, limit: int = 100) -> List[ReleaseRelation]:
        return self.repository.get_by_freeze_order_id(freeze_order_id, skip, limit)

    def create_relation(self, relation_data: ReleaseRelationCreate) -> Optional[ReleaseRelation]:
        freeze_order = self.freeze_order_repo.get_by_id(relation_data.freeze_order_id)
        if not freeze_order or freeze_order.status != FreezeStatus.APPROVED:
            return None

        relation = ReleaseRelation(
            freeze_order_id=relation_data.freeze_order_id,
            release_version=relation_data.release_version,
            release_channel=relation_data.release_channel,
            release_note=relation_data.release_note,
            released_by=relation_data.released_by
        )
        return self.repository.create(relation)

    def update_relation(self, relation_id: int, relation_data: ReleaseRelationCreate) -> Optional[ReleaseRelation]:
        relation = self.repository.get_by_id(relation_id)
        if not relation:
            return None

        relation.release_version = relation_data.release_version
        relation.release_channel = relation_data.release_channel
        relation.release_note = relation_data.release_note
        relation.released_by = relation_data.released_by

        return self.repository.update(relation)

    def delete_relation(self, relation_id: int) -> bool:
        return self.repository.delete(relation_id)
