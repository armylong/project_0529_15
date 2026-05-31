from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.models import ReviewComment
from ..schemas.schemas import ReviewCommentCreate, ReviewCommentUpdate
from ..repositories.review_comment_repository import ReviewCommentRepository

class ReviewCommentService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = ReviewCommentRepository(db)

    def get_all_comments(self, skip: int = 0, limit: int = 100) -> List[ReviewComment]:
        return self.repository.get_all(skip, limit)

    def get_comment_by_id(self, comment_id: int) -> Optional[ReviewComment]:
        return self.repository.get_by_id(comment_id)

    def get_comments_by_experiment_id(self, experiment_id: int, skip: int = 0, limit: int = 100) -> List[ReviewComment]:
        return self.repository.get_by_experiment_id(experiment_id, skip, limit)

    def create_comment(self, comment_data: ReviewCommentCreate) -> ReviewComment:
        comment = ReviewComment(
            experiment_id=comment_data.experiment_id,
            reviewer=comment_data.reviewer,
            role=comment_data.role,
            comment_type=comment_data.comment_type,
            content=comment_data.content,
            is_approved=comment_data.is_approved
        )
        return self.repository.create(comment)

    def update_comment(self, comment_id: int, comment_data: ReviewCommentUpdate) -> Optional[ReviewComment]:
        comment = self.repository.get_by_id(comment_id)
        if not comment:
            return None

        update_data = comment_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            if value is not None:
                setattr(comment, key, value)

        return self.repository.update(comment)

    def delete_comment(self, comment_id: int) -> bool:
        return self.repository.delete(comment_id)
