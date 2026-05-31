import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { CredibilityScore, ExperimentVersion, MetricDefinition, SampleStatistics, AnomalyEvent, ReviewComment } from '@/types'
import { credibilityApi, versionApi, metricApi, sampleStatsApi, anomalyEventApi, reviewCommentApi } from '@/services'

export const useExperimentDetailStore = defineStore('experimentDetail', () => {
  const versions = ref<ExperimentVersion[]>([])
  const metrics = ref<MetricDefinition[]>([])
  const sampleStats = ref<SampleStatistics[]>([])
  const anomalyEvents = ref<AnomalyEvent[]>([])
  const reviewComments = ref<ReviewComment[]>([])
  const credibilityScore = ref<CredibilityScore | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)

  const fetchVersionsByExperimentId = async (experimentId: number) => {
    loading.value = true
    error.value = null
    try {
      versions.value = await versionApi.getByExperimentId(experimentId)
    } catch (e) {
      error.value = '获取版本列表失败'
      console.error(e)
    } finally {
      loading.value = false
    }
  }

  const fetchMetricsByExperimentId = async (experimentId: number) => {
    loading.value = true
    error.value = null
    try {
      metrics.value = await metricApi.getByExperimentId(experimentId)
    } catch (e) {
      error.value = '获取指标列表失败'
      console.error(e)
    } finally {
      loading.value = false
    }
  }

  const fetchSampleStatsByVersionId = async (versionId: number) => {
    loading.value = true
    error.value = null
    try {
      sampleStats.value = await sampleStatsApi.getByVersionId(versionId)
    } catch (e) {
      error.value = '获取样本统计失败'
      console.error(e)
    } finally {
      loading.value = false
    }
  }

  const fetchAnomalyEventsByExperimentId = async (experimentId: number) => {
    loading.value = true
    error.value = null
    try {
      anomalyEvents.value = await anomalyEventApi.getByExperimentId(experimentId)
    } catch (e) {
      error.value = '获取异常事件失败'
      console.error(e)
    } finally {
      loading.value = false
    }
  }

  const fetchReviewCommentsByExperimentId = async (experimentId: number) => {
    loading.value = true
    error.value = null
    try {
      reviewComments.value = await reviewCommentApi.getByExperimentId(experimentId)
    } catch (e) {
      error.value = '获取复核意见失败'
      console.error(e)
    } finally {
      loading.value = false
    }
  }

  const fetchCredibilityScore = async (experimentId: number) => {
    loading.value = true
    error.value = null
    try {
      credibilityScore.value = await credibilityApi.getScore(experimentId)
    } catch (e) {
      error.value = '获取可信度评分失败'
      console.error(e)
    } finally {
      loading.value = false
    }
  }

  const createReviewComment = async (data: { experiment_id: number; reviewer: string; content: string; role?: string; comment_type?: string; is_approved?: boolean }) => {
    loading.value = true
    error.value = null
    try {
      const created = await reviewCommentApi.create(data)
      reviewComments.value.unshift(created)
      return created
    } catch (e) {
      error.value = '创建复核意见失败'
      console.error(e)
      throw e
    } finally {
      loading.value = false
    }
  }

  const resolveAnomalyEvent = async (eventId: number, resolutionNote?: string) => {
    loading.value = true
    error.value = null
    try {
      const resolved = await anomalyEventApi.resolve(eventId, resolutionNote)
      const index = anomalyEvents.value.findIndex(e => e.id === eventId)
      if (index !== -1) {
        anomalyEvents.value[index] = resolved
      }
      return resolved
    } catch (e) {
      error.value = '标记异常事件已解决失败'
      console.error(e)
      throw e
    } finally {
      loading.value = false
    }
  }

  return {
    versions,
    metrics,
    sampleStats,
    anomalyEvents,
    reviewComments,
    credibilityScore,
    loading,
    error,
    fetchVersionsByExperimentId,
    fetchMetricsByExperimentId,
    fetchSampleStatsByVersionId,
    fetchAnomalyEventsByExperimentId,
    fetchReviewCommentsByExperimentId,
    fetchCredibilityScore,
    createReviewComment,
    resolveAnomalyEvent
  }
})
