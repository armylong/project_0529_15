import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { Experiment, ExperimentStatus } from '@/types'
import { experimentApi } from '@/services'

export const useExperimentStore = defineStore('experiment', () => {
  const experiments = ref<Experiment[]>([])
  const currentExperiment = ref<Experiment | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)

  const fetchExperiments = async (params?: { skip?: number; limit?: number; status?: ExperimentStatus }) => {
    loading.value = true
    error.value = null
    try {
      experiments.value = await experimentApi.getAll(params)
    } catch (e) {
      error.value = '获取实验列表失败'
      console.error(e)
    } finally {
      loading.value = false
    }
  }

  const fetchPendingReviewExperiments = async (params?: { skip?: number; limit?: number }) => {
    loading.value = true
    error.value = null
    try {
      experiments.value = await experimentApi.getPendingReview(params)
    } catch (e) {
      error.value = '获取待复核实验列表失败'
      console.error(e)
    } finally {
      loading.value = false
    }
  }

  const fetchExperimentById = async (id: number) => {
    loading.value = true
    error.value = null
    try {
      currentExperiment.value = await experimentApi.getById(id)
    } catch (e) {
      error.value = '获取实验详情失败'
      console.error(e)
    } finally {
      loading.value = false
    }
  }

  const createExperiment = async (data: Partial<Experiment>) => {
    loading.value = true
    error.value = null
    try {
      const created = await experimentApi.create(data)
      experiments.value.unshift(created)
      return created
    } catch (e) {
      error.value = '创建实验失败'
      console.error(e)
      throw e
    } finally {
      loading.value = false
    }
  }

  const updateExperiment = async (id: number, data: Partial<Experiment>) => {
    loading.value = true
    error.value = null
    try {
      const updated = await experimentApi.update(id, data)
      const index = experiments.value.findIndex(e => e.id === id)
      if (index !== -1) {
        experiments.value[index] = updated
      }
      if (currentExperiment.value?.id === id) {
        currentExperiment.value = updated
      }
      return updated
    } catch (e) {
      error.value = '更新实验失败'
      console.error(e)
      throw e
    } finally {
      loading.value = false
    }
  }

  const updateExperimentStatus = async (id: number, status: ExperimentStatus) => {
    loading.value = true
    error.value = null
    try {
      const updated = await experimentApi.updateStatus(id, status)
      const index = experiments.value.findIndex(e => e.id === id)
      if (index !== -1) {
        experiments.value[index] = updated
      }
      if (currentExperiment.value?.id === id) {
        currentExperiment.value = updated
      }
      return updated
    } catch (e) {
      error.value = '更新实验状态失败'
      console.error(e)
      throw e
    } finally {
      loading.value = false
    }
  }

  const deleteExperiment = async (id: number) => {
    loading.value = true
    error.value = null
    try {
      await experimentApi.delete(id)
      experiments.value = experiments.value.filter(e => e.id !== id)
      if (currentExperiment.value?.id === id) {
        currentExperiment.value = null
      }
    } catch (e) {
      error.value = '删除实验失败'
      console.error(e)
      throw e
    } finally {
      loading.value = false
    }
  }

  return {
    experiments,
    currentExperiment,
    loading,
    error,
    fetchExperiments,
    fetchPendingReviewExperiments,
    fetchExperimentById,
    createExperiment,
    updateExperiment,
    updateExperimentStatus,
    deleteExperiment
  }
})
