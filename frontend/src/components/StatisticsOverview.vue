<template>
  <n-card title="实验状态" :bordered="false" class="status-card">
    <n-grid :cols="4" :x-gap="12" :y-gap="12">
      <n-gi>
        <n-statistic label="总实验数" :value="statistics?.total_experiments || 0">
          <template #suffix>个</template>
        </n-statistic>
      </n-gi>
      <n-gi>
        <n-statistic label="待复核" :value="statistics?.pending_review || 0">
          <template #suffix>个</template>
          <n-tag type="warning" size="small">需处理</n-tag>
        </n-statistic>
      </n-gi>
      <n-gi>
        <n-statistic label="已冻结" :value="statistics?.frozen || 0">
          <template #suffix>个</template>
          <n-tag type="success" size="small">已确认</n-tag>
        </n-statistic>
      </n-gi>
      <n-gi>
        <n-statistic label="已发布" :value="statistics?.released || 0">
          <template #suffix>个</template>
          <n-tag type="info" size="small">已完成</n-tag>
        </n-statistic>
      </n-gi>
    </n-grid>
    <n-divider />
    <n-grid :cols="3" :x-gap="12">
      <n-gi>
        <n-statistic label="提前停止" :value="statistics?.early_stop_count || 0">
          <template #suffix>个</template>
        </n-statistic>
      </n-gi>
      <n-gi>
        <n-statistic label="异常事件" :value="statistics?.anomaly_events_count || 0">
          <template #suffix>个</template>
          <n-tag v-if="statistics?.anomaly_events_count > 0" type="error" size="small">待处理</n-tag>
        </n-statistic>
      </n-gi>
      <n-gi>
        <n-statistic label="平均可信度" :value="statistics?.avg_credibility_score || 0" :precision="1">
          <template #suffix>分</template>
        </n-statistic>
      </n-gi>
    </n-grid>
  </n-card>
</template>

<script setup lang="ts">
import { NCard, NGrid, NGi, NStatistic, NDivider, NTag } from 'naive-ui'
import type { Statistics } from '@/types'

defineProps<{
  statistics: Statistics | null
}>()
</script>

<style scoped>
.status-card {
  margin-bottom: 16px;
}
</style>
