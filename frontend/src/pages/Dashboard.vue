<template>
  <div class="dashboard">
    <n-h1>实验结论复核与发布冻结工作台</n-h1>

    <statistics-overview :statistics="statisticsStore.statistics" />

    <n-grid :cols="2" :x-gap="16" :y-gap="16">
      <n-gi>
        <pending-experiments-list
          :experiments="experimentStore.experiments"
          :loading="experimentStore.loading"
          @refresh="fetchPendingReview"
          @view="handleViewExperiment"
        />
      </n-gi>
      <n-gi>
        <pending-freeze-orders-panel />
      </n-gi>
    </n-grid>

    <n-grid :cols="1" :y-gap="16" style="margin-top: 16px;">
      <n-gi>
        <recent-activities-panel />
      </n-gi>
    </n-grid>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { NH1, NGrid, NGi } from 'naive-ui'
import { useExperimentStore, useStatisticsStore } from '@/stores'
import StatisticsOverview from '@/components/StatisticsOverview.vue'
import PendingExperimentsList from '@/features/dashboard/PendingExperimentsList.vue'
import PendingFreezeOrdersPanel from '@/features/dashboard/PendingFreezeOrdersPanel.vue'
import RecentActivitiesPanel from '@/features/dashboard/RecentActivitiesPanel.vue'

const router = useRouter()
const experimentStore = useExperimentStore()
const statisticsStore = useStatisticsStore()

const fetchPendingReview = async () => {
  await Promise.all([
    experimentStore.fetchPendingReviewExperiments(),
    statisticsStore.fetchStatistics()
  ])
}

const handleViewExperiment = (experimentId: number) => {
  router.push(`/experiments/${experimentId}`)
}

onMounted(() => {
  fetchPendingReview()
})
</script>

<style scoped>
.dashboard {
  padding: 16px;
}
</style>
