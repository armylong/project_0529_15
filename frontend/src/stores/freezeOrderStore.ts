import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { FreezeOrder } from '@/types'
import { freezeOrderApi } from '@/services'

export const useFreezeOrderStore = defineStore('freezeOrder', () => {
  const freezeOrders = ref<FreezeOrder[]>([])
  const currentOrder = ref<FreezeOrder | null>(null)
  const loading = ref(false)
  const error = ref<string | null>(null)

  const fetchFreezeOrders = async (params?: { skip?: number; limit?: number }) => {
    loading.value = true
    error.value = null
    try {
      freezeOrders.value = await freezeOrderApi.getAll(params)
    } catch (e) {
      error.value = '获取冻结单列表失败'
      console.error(e)
    } finally {
      loading.value = false
    }
  }

  const fetchPendingFreezeOrders = async (params?: { skip?: number; limit?: number }) => {
    loading.value = true
    error.value = null
    try {
      freezeOrders.value = await freezeOrderApi.getPending(params)
    } catch (e) {
      error.value = '获取待审批冻结单失败'
      console.error(e)
    } finally {
      loading.value = false
    }
  }

  const fetchFreezeOrderById = async (id: number) => {
    loading.value = true
    error.value = null
    try {
      currentOrder.value = await freezeOrderApi.getById(id)
    } catch (e) {
      error.value = '获取冻结单详情失败'
      console.error(e)
    } finally {
      loading.value = false
    }
  }

  const createFreezeOrder = async (data: { experiment_id: number; requested_by: string; freeze_reason?: string; freeze_note?: string }) => {
    loading.value = true
    error.value = null
    try {
      const created = await freezeOrderApi.create(data)
      freezeOrders.value.unshift(created)
      return created
    } catch (e) {
      error.value = '创建冻结单失败'
      console.error(e)
      throw e
    } finally {
      loading.value = false
    }
  }

  const approveFreezeOrder = async (id: number, approvedBy: string) => {
    loading.value = true
    error.value = null
    try {
      const approved = await freezeOrderApi.approve(id, approvedBy)
      const index = freezeOrders.value.findIndex(o => o.id === id)
      if (index !== -1) {
        freezeOrders.value[index] = approved
      }
      return approved
    } catch (e) {
      error.value = '审批冻结单失败'
      console.error(e)
      throw e
    } finally {
      loading.value = false
    }
  }

  const rejectFreezeOrder = async (id: number, approvedBy: string, note?: string) => {
    loading.value = true
    error.value = null
    try {
      const rejected = await freezeOrderApi.reject(id, approvedBy, note)
      const index = freezeOrders.value.findIndex(o => o.id === id)
      if (index !== -1) {
        freezeOrders.value[index] = rejected
      }
      return rejected
    } catch (e) {
      error.value = '驳回冻结单失败'
      console.error(e)
      throw e
    } finally {
      loading.value = false
    }
  }

  const addNoteToFreezeOrder = async (id: number, note: string) => {
    loading.value = true
    error.value = null
    try {
      const updated = await freezeOrderApi.addNote(id, note)
      const index = freezeOrders.value.findIndex(o => o.id === id)
      if (index !== -1) {
        freezeOrders.value[index] = updated
      }
      return updated
    } catch (e) {
      error.value = '追加备注失败'
      console.error(e)
      throw e
    } finally {
      loading.value = false
    }
  }

  return {
    freezeOrders,
    currentOrder,
    loading,
    error,
    fetchFreezeOrders,
    fetchPendingFreezeOrders,
    fetchFreezeOrderById,
    createFreezeOrder,
    approveFreezeOrder,
    rejectFreezeOrder,
    addNoteToFreezeOrder
  }
})
