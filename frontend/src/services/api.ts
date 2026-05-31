import axios from 'axios'
import type {
  Experiment,
  ExperimentVersion,
  MetricDefinition,
  SampleStatistics,
  AnomalyEvent,
  ReviewComment,
  FreezeOrder,
  ReleaseRelation,
  CredibilityScore,
  Statistics,
  ExperimentStatus
} from '@/types'

const api = axios.create({
  baseURL: '/api/v1',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
})

api.interceptors.response.use(
  response => response.data,
  error => {
    console.error('API Error:', error)
    return Promise.reject(error)
  }
)

export const experimentApi = {
  getAll: (params?: { skip?: number; limit?: number; status?: ExperimentStatus }) =>
    api.get<Experiment[]>('/experiments', { params }),

  getPendingReview: (params?: { skip?: number; limit?: number }) =>
    api.get<Experiment[]>('/experiments/pending-review', { params }),

  getById: (id: number) =>
    api.get<Experiment>(`/experiments/${id}`),

  create: (data: Partial<Experiment>) =>
    api.post<Experiment>('/experiments', data),

  update: (id: number, data: Partial<Experiment>) =>
    api.put<Experiment>(`/experiments/${id}`, data),

  updateStatus: (id: number, status: ExperimentStatus) =>
    api.patch<Experiment>(`/experiments/${id}/status`, null, { params: { status } }),

  delete: (id: number) =>
    api.delete(`/experiments/${id}`)
}

export const versionApi = {
  getAll: (params?: { skip?: number; limit?: number }) =>
    api.get<ExperimentVersion[]>('/versions', { params }),

  getById: (id: number) =>
    api.get<ExperimentVersion>(`/versions/${id}`),

  getByExperimentId: (experimentId: number, params?: { skip?: number; limit?: number }) =>
    api.get<ExperimentVersion[]>(`/versions/experiment/${experimentId}`, { params }),

  create: (data: Partial<ExperimentVersion>) =>
    api.post<ExperimentVersion>('/versions', data),

  update: (id: number, data: Partial<ExperimentVersion>) =>
    api.put<ExperimentVersion>(`/versions/${id}`, data),

  delete: (id: number) =>
    api.delete(`/versions/${id}`)
}

export const metricApi = {
  getAll: (params?: { skip?: number; limit?: number; metric_type?: string }) =>
    api.get<MetricDefinition[]>('/metrics', { params }),

  getById: (id: number) =>
    api.get<MetricDefinition>(`/metrics/${id}`),

  getByVersionId: (versionId: number, params?: { skip?: number; limit?: number }) =>
    api.get<MetricDefinition[]>(`/metrics/version/${versionId}`, { params }),

  getByExperimentId: (experimentId: number, params?: { skip?: number; limit?: number }) =>
    api.get<MetricDefinition[]>(`/metrics/experiment/${experimentId}`, { params }),

  create: (data: Partial<MetricDefinition>) =>
    api.post<MetricDefinition>('/metrics', data),

  update: (id: number, data: Partial<MetricDefinition>) =>
    api.put<MetricDefinition>(`/metrics/${id}`, data),

  delete: (id: number) =>
    api.delete(`/metrics/${id}`)
}

export const sampleStatsApi = {
  getAll: (params?: { skip?: number; limit?: number }) =>
    api.get<SampleStatistics[]>('/sample-stats', { params }),

  getById: (id: number) =>
    api.get<SampleStatistics>(`/sample-stats/${id}`),

  getByVersionId: (versionId: number, params?: { skip?: number; limit?: number }) =>
    api.get<SampleStatistics[]>(`/sample-stats/version/${versionId}`, { params }),

  create: (data: Partial<SampleStatistics>) =>
    api.post<SampleStatistics>('/sample-stats', data),

  update: (id: number, data: Partial<SampleStatistics>) =>
    api.put<SampleStatistics>(`/sample-stats/${id}`, data),

  delete: (id: number) =>
    api.delete(`/sample-stats/${id}`)
}

export const anomalyEventApi = {
  getAll: (params?: { skip?: number; limit?: number }) =>
    api.get<AnomalyEvent[]>('/anomaly-events', { params }),

  getUnresolved: (params?: { skip?: number; limit?: number }) =>
    api.get<AnomalyEvent[]>('/anomaly-events/unresolved', { params }),

  getById: (id: number) =>
    api.get<AnomalyEvent>(`/anomaly-events/${id}`),

  getByExperimentId: (experimentId: number, params?: { skip?: number; limit?: number }) =>
    api.get<AnomalyEvent[]>(`/anomaly-events/experiment/${experimentId}`, { params }),

  getByMetricId: (metricId: number, params?: { skip?: number; limit?: number }) =>
    api.get<AnomalyEvent[]>(`/anomaly-events/metric/${metricId}`, { params }),

  create: (data: Partial<AnomalyEvent>) =>
    api.post<AnomalyEvent>('/anomaly-events', data),

  update: (id: number, data: Partial<AnomalyEvent>) =>
    api.put<AnomalyEvent>(`/anomaly-events/${id}`, data),

  resolve: (id: number, resolutionNote?: string) =>
    api.post<AnomalyEvent>(`/anomaly-events/${id}/resolve`, null, { params: { resolution_note: resolutionNote } }),

  delete: (id: number) =>
    api.delete(`/anomaly-events/${id}`)
}

export const reviewCommentApi = {
  getAll: (params?: { skip?: number; limit?: number }) =>
    api.get<ReviewComment[]>('/review-comments', { params }),

  getById: (id: number) =>
    api.get<ReviewComment>(`/review-comments/${id}`),

  getByExperimentId: (experimentId: number, params?: { skip?: number; limit?: number }) =>
    api.get<ReviewComment[]>(`/review-comments/experiment/${experimentId}`, { params }),

  create: (data: Partial<ReviewComment>) =>
    api.post<ReviewComment>('/review-comments', data),

  update: (id: number, data: Partial<ReviewComment>) =>
    api.put<ReviewComment>(`/review-comments/${id}`, data),

  delete: (id: number) =>
    api.delete(`/review-comments/${id}`)
}

export const freezeOrderApi = {
  getAll: (params?: { skip?: number; limit?: number }) =>
    api.get<FreezeOrder[]>('/freeze-orders', { params }),

  getPending: (params?: { skip?: number; limit?: number }) =>
    api.get<FreezeOrder[]>('/freeze-orders/pending', { params }),

  getById: (id: number) =>
    api.get<FreezeOrder>(`/freeze-orders/${id}`),

  getByExperimentId: (experimentId: number, params?: { skip?: number; limit?: number }) =>
    api.get<FreezeOrder[]>(`/freeze-orders/experiment/${experimentId}`, { params }),

  create: (data: { experiment_id: number; requested_by: string; freeze_reason?: string; freeze_note?: string }) =>
    api.post<FreezeOrder>('/freeze-orders', data),

  update: (id: number, data: Partial<FreezeOrder>) =>
    api.put<FreezeOrder>(`/freeze-orders/${id}`, data),

  approve: (id: number, approvedBy: string) =>
    api.post<FreezeOrder>(`/freeze-orders/${id}/approve`, null, { params: { approved_by: approvedBy } }),

  reject: (id: number, approvedBy: string, note?: string) =>
    api.post<FreezeOrder>(`/freeze-orders/${id}/reject`, null, { params: { approved_by: approvedBy, note } }),

  addNote: (id: number, note: string) =>
    api.post<FreezeOrder>(`/freeze-orders/${id}/note`, null, { params: { note } }),

  delete: (id: number) =>
    api.delete(`/freeze-orders/${id}`)
}

export const releaseRelationApi = {
  getAll: (params?: { skip?: number; limit?: number }) =>
    api.get<ReleaseRelation[]>('/release-relations', { params }),

  getById: (id: number) =>
    api.get<ReleaseRelation>(`/release-relations/${id}`),

  getByFreezeOrderId: (freezeOrderId: number, params?: { skip?: number; limit?: number }) =>
    api.get<ReleaseRelation[]>(`/release-relations/freeze-order/${freezeOrderId}`, { params }),

  create: (data: Partial<ReleaseRelation>) =>
    api.post<ReleaseRelation>('/release-relations', data),

  delete: (id: number) =>
    api.delete(`/release-relations/${id}`)
}

export const credibilityApi = {
  getScore: (experimentId: number) =>
    api.get<CredibilityScore>(`/credibility/${experimentId}`)
}

export const statisticsApi = {
  getStatistics: () =>
    api.get<Statistics>('/statistics')
}

export default api
