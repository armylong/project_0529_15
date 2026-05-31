import { defineStore } from 'pinia'
import { ref } from 'vue'

export interface LoadingState {
  experiments: boolean
  freezeOrders: boolean
  statistics: boolean
  [key: string]: boolean
}

export const useLoadingStore = defineStore('loading', () => {
  const states = ref<LoadingState>({
    experiments: false,
    freezeOrders: false,
    statistics: false
  })

  const setLoading = (key: string, value: boolean) => {
    states.value[key] = value
  }

  const isLoading = (key: string) => {
    return states.value[key] || false
  }

  return {
    states,
    setLoading,
    isLoading
  }
})
