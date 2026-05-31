export enum ExperimentStatus {
  DRAFT = 'draft',
  RUNNING = 'running',
  PAUSED = 'paused',
  STOPPED_EARLY = 'stopped_early',
  COMPLETED = 'completed',
  FROZEN = 'frozen',
  RELEASED = 'released'
}

export enum MetricType {
  CORE = 'core',
  GUARDRAIL = 'guardrail',
  SECONDARY = 'secondary'
}

export enum MetricDirection {
  POSITIVE = 'positive',
  NEGATIVE = 'negative',
  NEUTRAL = 'neutral'
}

export enum FreezeStatus {
  PENDING = 'pending',
  APPROVED = 'approved',
  REJECTED = 'rejected'
}

export interface Experiment {
  id: number
  name: string
  description?: string
  owner: string
  team?: string
  tags?: string
  status: ExperimentStatus
  start_date?: string
  end_date?: string
  planned_duration_days: number
  is_early_stop: boolean
  early_stop_reason?: string
  created_at: string
  updated_at: string
}

export interface ExperimentVersion {
  id: number
  experiment_id: number
  version_number: string
  description?: string
  hypothesis?: string
  control_group_ratio: number
  treatment_group_ratio: number
  min_sample_size: number
  actual_sample_size: number
  observation_days: number
  created_at: string
  updated_at: string
  metrics?: MetricDefinition[]
  sample_stats?: SampleStatistics[]
}

export interface MetricDefinition {
  id: number
  version_id: number
  name: string
  code: string
  metric_type: MetricType
  direction: MetricDirection
  formula?: string
  aggregation_method?: string
  description?: string
  baseline_value?: number
  expected_change?: number
  created_at: string
  updated_at: string
}

export interface SampleStatistics {
  id: number
  version_id: number
  group_name: string
  sample_size: number
  exposure_count: number
  conversion_count: number
  conversion_rate: number
  mean_value?: number
  std_value?: number
  recorded_at: string
}

export interface AnomalyEvent {
  id: number
  metric_id: number
  experiment_id: number
  anomaly_type: string
  description?: string
  severity: string
  detected_at: string
  resolved_at?: string
  is_resolved: boolean
  resolution_note?: string
}

export interface ReviewComment {
  id: number
  experiment_id: number
  reviewer: string
  role?: string
  comment_type?: string
  content: string
  is_approved?: boolean
  created_at: string
  updated_at: string
}

export interface FreezeOrder {
  id: number
  experiment_id: number
  order_number: string
  status: FreezeStatus
  credibility_score?: number
  credibility_factors?: string
  sample_achievement_rate?: number
  anomaly_count: number
  metric_conflict_flag: boolean
  early_stop_discount: number
  freeze_reason?: string
  freeze_note?: string
  requested_by: string
  approved_by?: string
  frozen_at?: string
  created_at: string
  updated_at: string
}

export interface ReleaseRelation {
  id: number
  freeze_order_id: number
  release_version: string
  release_channel?: string
  release_note?: string
  released_by?: string
  released_at: string
  created_at: string
}

export interface CredibilityScore {
  score: number
  factors: {
    sample_achievement_rate: number
    metric_consistency: number
    observation_days: number
    anomaly_count: number
    early_stop: boolean
    base_score: number
    sample_score: number
    consistency_score: number
    observation_score: number
    early_stop_discount: number
    anomaly_discount: number
  }
  sample_achievement_rate: number
  anomaly_count: number
  metric_consistency: number
  observation_days: number
  early_stop_discount: number
  final_score: number
}

export interface Statistics {
  total_experiments: number
  pending_review: number
  frozen: number
  released: number
  early_stop_count: number
  anomaly_events_count: number
  avg_credibility_score: number
}
