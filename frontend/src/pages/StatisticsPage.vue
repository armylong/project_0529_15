<template>
  <div class="statistics-page">
    <n-h1>复核统计页</n-h1>

    <statistics-overview :statistics="statisticsStore.statistics" />

    <n-grid :cols="2" :x-gap="16" :y-gap="16">
      <n-gi>
        <n-card title="实验状态分布" size="small">
          <n-progress type="dashboard" :percentage="completedPercentage" :height="120">
            <template #default>
              <span>已完成</span>
              <br />
              <span>{{ completedPercentage.toFixed(1) }}%</span>
            </template>
          </n-progress>
          <n-divider />
          <n-descriptions :column="1" size="small">
            <n-descriptions-item label="总实验数">{{ statisticsStore.statistics?.total_experiments || 0 }}</n-descriptions-item>
            <n-descriptions-item label="进行中">{{ statisticsStore.statistics?.total_experiments - (statisticsStore.statistics?.pending_review || 0) - (statisticsStore.statistics?.frozen || 0) - (statisticsStore.statistics?.released || 0) }}</n-descriptions-item>
          </n-descriptions>
        </n-card>
      </n-gi>
      <n-gi>
        <n-card title="可信度评分分布" size="small">
          <n-progress type="dashboard" :percentage="credibilityPercentage" :height="120" :status="credibilityStatus">
            <template #default>
              <span>平均分</span>
              <br />
              <span>{{ statisticsStore.statistics?.avg_credibility_score || 0 }}</span>
            </template>
          </n-progress>
          <n-divider />
          <n-descriptions :column="1" size="small">
            <n-descriptions-item label="优秀(80+分)">
              {{ excellentCount }}个
            </n-descriptions-item>
            <n-descriptions-item label="良好(60-80分)">
              {{ goodCount }}个
            </n-descriptions-item>
            <n-descriptions-item label="需改进(<60分)">
              {{ poorCount }}个
            </n-descriptions-item>
          </n-descriptions>
        </n-card>
      </n-gi>
    </n-grid>

    <n-grid :cols="1" :y-gap="16" style="margin-top: 16px;">
      <n-gi>
        <n-card title="异常事件统计" size="small">
          <n-alert type="warning" v-if="(statisticsStore.statistics?.anomaly_events_count || 0) > 0">
            当前有 {{ statisticsStore.statistics?.anomaly_events_count }} 个未解决的异常事件
          </n-alert>
          <n-empty v-else description="暂无未解决的异常事件" />
        </n-card>
      </n-gi>
    </n-grid>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted } from 'vue'
import { NH1, NGrid, NGi, NCard, NProgress, NDivider, NDescriptions, NDescriptionsItem, NAlert, NEmpty } from 'naive-ui'
import { useStatisticsStore, useFreezeOrderStore } from '@/stores'

const statisticsStore = useStatisticsStore()
const freezeOrderStore = useFreezeOrderStore()

const completedPercentage = computed(() => {
  const stats = statisticsStore.statistics
  if (!stats || !stats.total_experiments) return 0
  return ((stats.completed + stats.frozen + stats.released) / stats.total_experiments) * 100
})

const credibilityPercentage = computed(() => {
  return statisticsStore.statistics?.avg_credibility_score || 0
})

const credibilityStatus = computed(() => {
  const score = statisticsStore.statistics?.avg_credibility_score || 0
  if (score >= 80) return 'success'
  if (score >= 60) return 'warning'
  return 'error'
})

const excellentCount = computed(() => {
  return freezeOrderStore.freezeOrders.filter(o => (o.credibility_score || 0) >= 80).length
})

const goodCount = computed(() => {
  const orders = freezeOrderStore.freezeOrders
  return orders.filter(o => {
    const score = o.credibility_score || 0
    return score >= 60 && score < 80
  }).length
})

const poorCount = computed(() => {
  return freezeOrderStore.freezeOrders.filter(o => (o.credibility_score || 0) < 60).length
})

onMounted(async () => {
  await statisticsStore.fetchStatistics()
  await freezeOrderStore.fetchFreezeOrders()
})
</script>

<style scoped>
.statistics-page {
  padding: 16px;
}
</style>
