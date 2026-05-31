<template>
  <n-card title="异常波动记录" :bordered="false" size="small">
    <template #header-extra>
      <n-tag type="error" size="small">{{ unresolvedCount }}个未解决</n-tag>
    </template>

    <n-table :bordered="false" :single-line="false" size="small" v-if="anomalyEvents.length">
      <thead>
        <tr>
          <th>类型</th>
          <th>描述</th>
          <th>严重程度</th>
          <th>检测时间</th>
          <th>状态</th>
          <th>操作</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="event in anomalyEvents" :key="event.id">
          <td>{{ event.anomaly_type }}</td>
          <td>{{ event.description || '-' }}</td>
          <td>
            <n-tag :type="severityType(event.severity)" size="small">
              {{ severityText(event.severity) }}
            </n-tag>
          </td>
          <td>{{ formatDateTime(event.detected_at) }}</td>
          <td>
            <n-tag :type="event.is_resolved ? 'success' : 'error'" size="small">
              {{ event.is_resolved ? '已解决' : '未解决' }}
            </n-tag>
          </td>
          <td>
            <n-button
              v-if="!event.is_resolved"
              type="primary"
              size="tiny"
              @click="handleResolve(event.id)"
            >
              标记解决
            </n-button>
          </td>
        </tr>
      </tbody>
    </n-table>

    <n-empty v-else description="暂无异常波动记录" />
  </n-card>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { NCard, NTable, NTag, NButton, NEmpty } from 'naive-ui'
import type { AnomalyEvent } from '@/types'
import dayjs from 'dayjs'

const props = defineProps<{
  anomalyEvents: AnomalyEvent[]
}>()

const emit = defineEmits<{
  resolve: [eventId: number]
}>()

const unresolvedCount = computed(() => props.anomalyEvents.filter(e => !e.is_resolved).length)

const severityType = (severity: string) => {
  switch (severity) {
    case 'high': return 'error'
    case 'medium': return 'warning'
    default: return 'info'
  }
}

const severityText = (severity: string) => {
  switch (severity) {
    case 'high': return '高'
    case 'medium': return '中'
    default: return '低'
  }
}

const formatDateTime = (date?: string) => {
  return date ? dayjs(date).format('YYYY-MM-DD HH:mm') : '-'
}

const handleResolve = (eventId: number) => {
  emit('resolve', eventId)
}
</script>
