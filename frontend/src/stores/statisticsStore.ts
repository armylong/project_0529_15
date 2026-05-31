import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { Statistics } from '@/types'
import { statisticsApi } from '@/services'

export const useStatisticsStore = defineStore('statistics', () => {
  const statistics = ref<Statistics | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)

  const fetchStatistics = async () => {
    loading.value = true
    error.value = null
    try {
      statistics.value = await statisticsApi.getStatistics()
    } catch (e) {
      error.value = '获取统计数据失败'
      console.error(e)
    } finally {
      loading.value = false
    }
  }

  return {
    statistics,
    loading,
    error,
    fetchStatistics
  }
})
