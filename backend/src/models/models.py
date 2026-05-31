from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from ..db.database import Base

class ExperimentStatus(str, enum.Enum):
    DRAFT = "draft"
    RUNNING = "running"
    PAUSED = "paused"
    STOPPED_EARLY = "stopped_early"
    COMPLETED = "completed"
    FROZEN = "frozen"
    RELEASED = "released"

class MetricType(str, enum.Enum):
    CORE = "core"
    GUARDRAIL = "guardrail"
    SECONDARY = "secondary"

class MetricDirection(str, enum.Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"

class FreezeStatus(str, enum.Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"

class Experiment(Base):
    __tablename__ = "experiments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text)
    status = Column(SQLEnum(ExperimentStatus), default=ExperimentStatus.DRAFT)
    owner = Column(String(100), nullable=False)
    team = Column(String(100))
    tags = Column(String(500))
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    planned_duration_days = Column(Integer, default=14)
    is_early_stop = Column(Boolean, default=False)
    early_stop_reason = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    versions = relationship("ExperimentVersion", back_populates="experiment", cascade="all, delete-orphan")
    freeze_orders = relationship("FreezeOrder", back_populates="experiment", cascade="all, delete-orphan")

class ExperimentVersion(Base):
    __tablename__ = "experiment_versions"

    id = Column(Integer, primary_key=True, index=True)
    experiment_id = Column(Integer, ForeignKey("experiments.id"), nullable=False)
    version_number = Column(String(50), nullable=False)
    description = Column(Text)
    hypothesis = Column(Text)
    control_group_ratio = Column(Float, default=0.5)
    treatment_group_ratio = Column(Float, default=0.5)
    min_sample_size = Column(Integer, default=10000)
    actual_sample_size = Column(Integer, default=0)
    observation_days = Column(Integer, default=14)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    experiment = relationship("Experiment", back_populates="versions")
    metrics = relationship("MetricDefinition", back_populates="version", cascade="all, delete-orphan")
    sample_stats = relationship("SampleStatistics", back_populates="version", cascade="all, delete-orphan")

class MetricDefinition(Base):
    __tablename__ = "metric_definitions"

    id = Column(Integer, primary_key=True, index=True)
    version_id = Column(Integer, ForeignKey("experiment_versions.id"), nullable=False)
    name = Column(String(200), nullable=False)
    code = Column(String(100), nullable=False)
    metric_type = Column(SQLEnum(MetricType), nullable=False)
    direction = Column(SQLEnum(MetricDirection), nullable=False)
    formula = Column(Text)
    aggregation_method = Column(String(50))
    description = Column(Text)
    baseline_value = Column(Float)
    expected_change = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    version = relationship("ExperimentVersion", back_populates="metrics")
    anomaly_events = relationship("AnomalyEvent", back_populates="metric")

class SampleStatistics(Base):
    __tablename__ = "sample_statistics"

    id = Column(Integer, primary_key=True, index=True)
    version_id = Column(Integer, ForeignKey("experiment_versions.id"), nullable=False)
    group_name = Column(String(50), nullable=False)
    sample_size = Column(Integer, default=0)
    exposure_count = Column(Integer, default=0)
    conversion_count = Column(Integer, default=0)
    conversion_rate = Column(Float, default=0.0)
    mean_value = Column(Float)
    std_value = Column(Float)
    recorded_at = Column(DateTime, default=datetime.utcnow)

    version = relationship("ExperimentVersion", back_populates="sample_stats")

class AnomalyEvent(Base):
    __tablename__ = "anomaly_events"

    id = Column(Integer, primary_key=True, index=True)
    metric_id = Column(Integer, ForeignKey("metric_definitions.id"), nullable=False)
    experiment_id = Column(Integer, ForeignKey("experiments.id"), nullable=False)
    anomaly_type = Column(String(100), nullable=False)
    description = Column(Text)
    severity = Column(String(20), default="medium")
    detected_at = Column(DateTime, default=datetime.utcnow)
    resolved_at = Column(DateTime)
    is_resolved = Column(Boolean, default=False)
    resolution_note = Column(Text)

    metric = relationship("MetricDefinition", back_populates="anomaly_events")
    experiment = relationship("Experiment")

class ReviewComment(Base):
    __tablename__ = "review_comments"

    id = Column(Integer, primary_key=True, index=True)
    experiment_id = Column(Integer, ForeignKey("experiments.id"), nullable=False)
    reviewer = Column(String(100), nullable=False)
    role = Column(String(50))
    comment_type = Column(String(50))
    content = Column(Text, nullable=False)
    is_approved = Column(Boolean, default=None)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    experiment = relationship("Experiment")

class FreezeOrder(Base):
    __tablename__ = "freeze_orders"

    id = Column(Integer, primary_key=True, index=True)
    experiment_id = Column(Integer, ForeignKey("experiments.id"), nullable=False)
    order_number = Column(String(100), unique=True, nullable=False)
    status = Column(SQLEnum(FreezeStatus), default=FreezeStatus.PENDING)
    credibility_score = Column(Float)
    credibility_factors = Column(Text)
    sample_achievement_rate = Column(Float)
    anomaly_count = Column(Integer, default=0)
    metric_conflict_flag = Column(Boolean, default=False)
    early_stop_discount = Column(Float, default=0.0)
    freeze_reason = Column(Text)
    freeze_note = Column(Text)
    requested_by = Column(String(100), nullable=False)
    approved_by = Column(String(100))
    frozen_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    experiment = relationship("Experiment", back_populates="freeze_orders")
    release_records = relationship("ReleaseRelation", back_populates="freeze_order", cascade="all, delete-orphan")

class ReleaseRelation(Base):
    __tablename__ = "release_records"

    id = Column(Integer, primary_key=True, index=True)
    freeze_order_id = Column(Integer, ForeignKey("freeze_orders.id"), nullable=False)
    release_version = Column(String(100), nullable=False)
    release_channel = Column(String(100))
    release_note = Column(Text)
    released_by = Column(String(100))
    released_at = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)

    freeze_order = relationship("FreezeOrder", back_populates="release_records")
