from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from ...db import get_db
from ...schemas.schemas import ReviewCommentCreate, ReviewCommentUpdate, ReviewCommentDetail
from ...services.review_comment_service import ReviewCommentService

router = APIRouter(prefix="/review-comments", tags=["复核意见"])

@router.get("", response_model=List[ReviewCommentDetail])
def get_review_comments(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    service = ReviewCommentService(db)
    return service.get_all_comments(skip, limit)

@router.get("/{comment_id}", response_model=ReviewCommentDetail)
def get_review_comment(
    comment_id: int,
    db: Session = Depends(get_db)
):
    service = ReviewCommentService(db)
    comment = service.get_comment_by_id(comment_id)
    if not comment:
        raise HTTPException(status_code=404, detail="复核意见不存在")
    return comment

@router.get("/experiment/{experiment_id}", response_model=List[ReviewCommentDetail])
def get_review_comments_by_experiment(
    experiment_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    service = ReviewCommentService(db)
    return service.get_comments_by_experiment_id(experiment_id, skip, limit)

@router.post("", response_model=ReviewCommentDetail, status_code=201)
def create_review_comment(
    comment_data: ReviewCommentCreate,
    db: Session = Depends(get_db)
):
    service = ReviewCommentService(db)
    return service.create_comment(comment_data)

@router.put("/{comment_id}", response_model=ReviewCommentDetail)
def update_review_comment(
    comment_id: int,
    comment_data: ReviewCommentUpdate,
    db: Session = Depends(get_db)
):
    service = ReviewCommentService(db)
    comment = service.update_comment(comment_id, comment_data)
    if not comment:
        raise HTTPException(status_code=404, detail="复核意见不存在")
    return comment

@router.delete("/{comment_id}", status_code=204)
def delete_review_comment(
    comment_id: int,
    db: Session = Depends(get_db)
):
    service = ReviewCommentService(db)
    success = service.delete_comment(comment_id)
    if not success:
        raise HTTPException(status_code=404, detail="复核意见不存在")
