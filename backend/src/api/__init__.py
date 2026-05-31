from fastapi import APIRouter
from .routes import (
    experiment_router,
    version_router,
    metric_router,
    sample_stats_router,
    anomaly_event_router,
    review_comment_router,
    freeze_order_router,
    release_relation_router,
    credibility_router,
    statistics_router,
)

api_router = APIRouter()

api_router.include_router(experiment_router)
api_router.include_router(version_router)
api_router.include_router(metric_router)
api_router.include_router(sample_stats_router)
api_router.include_router(anomaly_event_router)
api_router.include_router(review_comment_router)
api_router.include_router(freeze_order_router)
api_router.include_router(release_relation_router)
api_router.include_router(credibility_router)
api_router.include_router(statistics_router)
