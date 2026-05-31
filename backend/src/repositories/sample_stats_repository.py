from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.models import SampleStatistics

class SampleStatsRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[SampleStatistics]:
        return self.db.query(SampleStatistics).offset(skip).limit(limit).all()

    def get_by_id(self, stats_id: int) -> Optional[SampleStatistics]:
        return self.db.query(SampleStatistics).filter(SampleStatistics.id == stats_id).first()

    def get_by_version_id(self, version_id: int, skip: int = 0, limit: int = 100) -> List[SampleStatistics]:
        return self.db.query(SampleStatistics).filter(
            SampleStatistics.version_id == version_id
        ).offset(skip).limit(limit).all()

    def create(self, stats: SampleStatistics) -> SampleStatistics:
        self.db.add(stats)
        self.db.commit()
        self.db.refresh(stats)
        return stats

    def update(self, stats: SampleStatistics) -> SampleStatistics:
        self.db.commit()
        self.db.refresh(stats)
        return stats

    def delete(self, stats_id: int) -> bool:
        stats = self.get_by_id(stats_id)
        if stats:
            self.db.delete(stats)
            self.db.commit()
            return True
        return False
