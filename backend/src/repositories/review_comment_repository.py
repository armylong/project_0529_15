from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.models import ReviewComment

class ReviewCommentRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self, skip: int = 0, limit: int = 100) -> List[ReviewComment]:
        return self.db.query(ReviewComment).offset(skip).limit(limit).all()

    def get_by_id(self, comment_id: int) -> Optional[ReviewComment]:
        return self.db.query(ReviewComment).filter(ReviewComment.id == comment_id).first()

    def get_by_experiment_id(self, experiment_id: int, skip: int = 0, limit: int = 100) -> List[ReviewComment]:
        return self.db.query(ReviewComment).filter(
            ReviewComment.experiment_id == experiment_id
        ).order_by(ReviewComment.created_at.desc()).offset(skip).limit(limit).all()

    def create(self, comment: ReviewComment) -> ReviewComment:
        self.db.add(comment)
        self.db.commit()
        self.db.refresh(comment)
        return comment

    def update(self, comment: ReviewComment) -> ReviewComment:
        self.db.commit()
        self.db.refresh(comment)
        return comment

    def delete(self, comment_id: int) -> bool:
        comment = self.get_by_id(comment_id)
        if comment:
            self.db.delete(comment)
            self.db.commit()
            return True
        return False
