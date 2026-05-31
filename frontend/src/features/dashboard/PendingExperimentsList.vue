<template>
  <n-card title="待复核实验队列" :bordered="false">
    <template #header-extra>
      <n-button type="primary" @click="$emit('refresh')" :loading="loading">
        刷新
      </n-button>
    </template>

    <n-table :bordered="false" :single-line="false" size="small">
      <thead>
        <tr>
          <th>实验名称</th>
          <th>负责人</th>
          <th>团队</th>
          <th>状态</th>
          <th>开始日期</th>
          <th>观察周期</th>
          <th>操作</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="exp in experiments" :key="exp.id">
          <td>{{ exp.name }}</td>
          <td>{{ exp.owner }}</td>
          <td>{{ exp.team || '-' }}</td>
          <td>
            <n-tag :type="statusType(exp.status)" size="small">
              {{ statusText(exp.status) }}
            </n-tag>
          </td>
          <td>{{ formatDate(exp.start_date) }}</td>
          <td>{{ exp.planned_duration_days }}天</td>
          <td>
            <n-button type="primary" size="tiny" @click="$emit('view', exp.id)">
              查看详情
            </n-button>
          </td>
        </tr>
      </tbody>
    </n-table>

    <n-empty v-if="!experiments.length && !loading" description="暂无待复核实验" />

    <n-spin v-if="loading" />
  </n-card>
</template>

<script setup lang="ts">
import { NCard, NTable, NTag, NButton, NEmpty, NSpin } from 'naive-ui'
import type { Experiment, ExperimentStatus } from '@/types'
import dayjs from 'dayjs'

defineProps<{
  experiments: Experiment[]
  loading: boolean
}>()

defineEmits<{
  refresh: []
  view: [experimentId: number]
}>()

const statusType = (status: ExperimentStatus) => {
  switch (status) {
    case 'completed': return 'success'
    case 'stopped_early': return 'warning'
    default: return 'default'
  }
}

const statusText = (status: ExperimentStatus) => {
  const map: Record<ExperimentStatus, string> = {
    draft: '草稿',
    running: '进行中',
    paused: '已暂停',
    stopped_early: '提前停止',
    completed: '已完成',
    frozen: '已冻结',
    released: '已发布'
  }
  return map[status]
}

const formatDate = (date?: string) => {
  return date ? dayjs(date).format('YYYY-MM-DD') : '-'
}
</script>
