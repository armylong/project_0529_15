from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List
from enum import Enum

class ExperimentStatus(str, Enum):
    DRAFT = "draft"
    RUNNING = "running"
    PAUSED = "paused"
    STOPPED_EARLY = "stopped_early"
    COMPLETED = "completed"
    FROZEN = "frozen"
    RELEASED = "released"

class MetricType(str, Enum):
    CORE = "core"
    GUARDRAIL = "guardrail"
    SECONDARY = "secondary"

class MetricDirection(str, Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"

class FreezeStatus(str, Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"

class ExperimentBase(BaseModel):
    name: str = Field(..., max_length=200)
    description: Optional[str] = None
    owner: str = Field(..., max_length=100)
    team: Optional[str] = None
    tags: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    planned_duration_days: int = 14
    is_early_stop: bool = False
    early_stop_reason: Optional[str] = None

class ExperimentCreate(ExperimentBase):
    pass

class ExperimentUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    description: Optional[str] = None
    owner: Optional[str] = Field(None, max_length=100)
    team: Optional[str] = None
    tags: Optional[str] = None
    status: Optional[ExperimentStatus] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    is_early_stop: Optional[bool] = None
    early_stop_reason: Optional[str] = None

class ExperimentVersionBase(BaseModel):
    version_number: str = Field(..., max_length=50)
    description: Optional[str] = None
    hypothesis: Optional[str] = None
    control_group_ratio: float = 0.5
    treatment_group_ratio: float = 0.5
    min_sample_size: int = 10000
    actual_sample_size: int = 0
    observation_days: int = 14

class ExperimentVersionCreate(ExperimentVersionBase):
    experiment_id: int

class ExperimentVersionUpdate(BaseModel):
    version_number: Optional[str] = Field(None, max_length=50)
    description: Optional[str] = None
    hypothesis: Optional[str] = None
    control_group_ratio: Optional[float] = None
    treatment_group_ratio: Optional[float] = None
    min_sample_size: Optional[int] = None
    actual_sample_size: Optional[int] = None
    observation_days: Optional[int] = None

class MetricDefinitionBase(BaseModel):
    name: str = Field(..., max_length=200)
    code: str = Field(..., max_length=100)
    metric_type: MetricType
    direction: MetricDirection
    formula: Optional[str] = None
    aggregation_method: Optional[str] = None
    description: Optional[str] = None
    baseline_value: Optional[float] = None
    expected_change: Optional[float] = None

class MetricDefinitionCreate(MetricDefinitionBase):
    version_id: int

class MetricDefinitionUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=200)
    code: Optional[str] = Field(None, max_length=100)
    metric_type: Optional[MetricType] = None
    direction: Optional[MetricDirection] = None
    formula: Optional[str] = None
    aggregation_method: Optional[str] = None
    description: Optional[str] = None
    baseline_value: Optional[float] = None
    expected_change: Optional[float] = None

class SampleStatisticsBase(BaseModel):
    group_name: str = Field(..., max_length=50)
    sample_size: int = 0
    exposure_count: int = 0
    conversion_count: int = 0
    conversion_rate: float = 0.0
    mean_value: Optional[float] = None
    std_value: Optional[float] = None

class SampleStatisticsCreate(SampleStatisticsBase):
    version_id: int

class SampleStatisticsUpdate(BaseModel):
    group_name: Optional[str] = Field(None, max_length=50)
    sample_size: Optional[int] = None
    exposure_count: Optional[int] = None
    conversion_count: Optional[int] = None
    conversion_rate: Optional[float] = None
    mean_value: Optional[float] = None
    std_value: Optional[float] = None

class AnomalyEventBase(BaseModel):
    anomaly_type: str = Field(..., max_length=100)
    description: Optional[str] = None
    severity: str = "medium"
    is_resolved: bool = False
    resolution_note: Optional[str] = None

class AnomalyEventCreate(AnomalyEventBase):
    metric_id: int
    experiment_id: int

class AnomalyEventUpdate(BaseModel):
    anomaly_type: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = None
    severity: Optional[str] = None
    is_resolved: Optional[bool] = None
    resolution_note: Optional[str] = None

class ReviewCommentBase(BaseModel):
    reviewer: str = Field(..., max_length=100)
    role: Optional[str] = None
    comment_type: Optional[str] = None
    content: str
    is_approved: Optional[bool] = None

class ReviewCommentCreate(ReviewCommentBase):
    experiment_id: int

class ReviewCommentUpdate(BaseModel):
    reviewer: Optional[str] = Field(None, max_length=100)
    role: Optional[str] = None
    comment_type: Optional[str] = None
    content: Optional[str] = None
    is_approved: Optional[bool] = None

class FreezeOrderBase(BaseModel):
    freeze_reason: Optional[str] = None
    freeze_note: Optional[str] = None

class FreezeOrderCreate(FreezeOrderBase):
    experiment_id: int
    requested_by: str = Field(..., max_length=100)

class FreezeOrderUpdate(BaseModel):
    status: Optional[FreezeStatus] = None
    approved_by: Optional[str] = Field(None, max_length=100)
    freeze_reason: Optional[str] = None
    freeze_note: Optional[str] = None

class ReleaseRelationBase(BaseModel):
    release_version: str = Field(..., max_length=100)
    release_channel: Optional[str] = None
    release_note: Optional[str] = None
    released_by: Optional[str] = Field(None, max_length=100)

class ReleaseRelationCreate(ReleaseRelationBase):
    freeze_order_id: int

class CredibilityScoreResponse(BaseModel):
    score: float
    factors: dict
    sample_achievement_rate: float
    anomaly_count: int
    metric_consistency: float
    observation_days: int
    early_stop_discount: float
    final_score: float

class StatisticsResponse(BaseModel):
    total_experiments: int
    pending_review: int
    frozen: int
    released: int
    early_stop_count: int
    anomaly_events_count: int
    avg_credibility_score: float

class MetricWithStats(MetricDefinitionBase):
    id: int
    version_id: int
    created_at: datetime
    updated_at: datetime
    anomaly_events: List[AnomalyEventBase] = []

    class Config:
        from_attributes = True

class VersionWithMetrics(ExperimentVersionBase):
    id: int
    experiment_id: int
    created_at: datetime
    updated_at: datetime
    metrics: List[MetricWithStats] = []
    sample_stats: List[SampleStatisticsBase] = []

    class Config:
        from_attributes = True

class ExperimentWithVersions(ExperimentBase):
    id: int
    status: ExperimentStatus
    created_at: datetime
    updated_at: datetime
    versions: List[VersionWithMetrics] = []

    class Config:
        from_attributes = True

class ExperimentListItem(ExperimentBase):
    id: int
    status: ExperimentStatus
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class ExperimentDetail(ExperimentWithVersions):
    freeze_orders: List[FreezeOrderBase] = []

    class Config:
        from_attributes = True

class FreezeOrderDetail(FreezeOrderBase):
    id: int
    experiment_id: int
    order_number: str
    status: FreezeStatus
    credibility_score: Optional[float]
    credibility_factors: Optional[str]
    sample_achievement_rate: Optional[float]
    anomaly_count: int
    metric_conflict_flag: bool
    early_stop_discount: float
    requested_by: str
    approved_by: Optional[str]
    frozen_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class ReviewCommentDetail(ReviewCommentBase):
    id: int
    experiment_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class AnomalyEventDetail(AnomalyEventBase):
    id: int
    metric_id: int
    experiment_id: int
    detected_at: datetime
    resolved_at: Optional[datetime]

    class Config:
        from_attributes = True

class SampleStatisticsDetail(SampleStatisticsBase):
    id: int
    version_id: int
    recorded_at: datetime

    class Config:
        from_attributes = True
