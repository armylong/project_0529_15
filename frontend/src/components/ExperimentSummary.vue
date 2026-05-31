<template>
  <n-card title="实验摘要" :bordered="false" size="small">
    <n-descriptions :column="2" label-placement="left" size="small">
      <n-descriptions-item label="实验名称">{{ experiment?.name }}</n-descriptions-item>
      <n-descriptions-item label="负责人">{{ experiment?.owner }}</n-descriptions-item>
      <n-descriptions-item label="所属团队">{{ experiment?.team || '-' }}</n-descriptions-item>
      <n-descriptions-item label="实验状态">
        <n-tag :type="statusType" size="small">{{ statusText }}</n-tag>
      </n-descriptions-item>
      <n-descriptions-item label="开始日期">{{ formatDate(experiment?.start_date) }}</n-descriptions-item>
      <n-descriptions-item label="结束日期">{{ formatDate(experiment?.end_date) || '进行中' }}</n-descriptions-item>
      <n-descriptions-item label="计划周期">{{ experiment?.planned_duration_days }}天</n-descriptions-item>
      <n-descriptions-item label="标签">{{ experiment?.tags || '-' }}</n-descriptions-item>
      <n-descriptions-item label="提前停止" :span="2">
        <n-tag v-if="experiment?.is_early_stop" type="warning" size="small">
          是 - {{ experiment?.early_stop_reason }}
        </n-tag>
        <span v-else>否</span>
      </n-descriptions-item>
      <n-descriptions-item label="实验描述" :span="2">
        {{ experiment?.description || '-' }}
      </n-descriptions-item>
    </n-descriptions>
  </n-card>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { NCard, NDescriptions, NDescriptionsItem, NTag } from 'naive-ui'
import type { Experiment } from '@/types'
import dayjs from 'dayjs'

const props = defineProps<{
  experiment: Experiment | null
}>()

const statusType = computed(() => {
  const status = props.experiment?.status
  switch (status) {
    case 'completed': return 'success'
    case 'running': return 'info'
    case 'frozen': return 'success'
    case 'released': return 'success'
    case 'stopped_early': return 'warning'
    case 'paused': return 'warning'
    default: return 'default'
  }
})

const statusText = computed(() => {
  const status = props.experiment?.status
  const map: Record<string, string> = {
    draft: '草稿',
    running: '进行中',
    paused: '已暂停',
    stopped_early: '提前停止',
    completed: '已完成',
    frozen: '已冻结',
    released: '已发布'
  }
  return map[status || ''] || status
})

const formatDate = (date?: string) => {
  return date ? dayjs(date).format('YYYY-MM-DD') : '-'
}
</script>
