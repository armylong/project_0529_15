<template>
  <n-card title="待审批冻结单" :bordered="false">
    <template #header-extra>
      <n-button text type="primary" @click="fetchPendingOrders">
        刷新
      </n-button>
    </template>

    <n-table :bordered="false" :single-line="false" size="small" v-if="pendingOrders.length">
      <thead>
        <tr>
          <th>冻结单号</th>
          <th>实验名称</th>
          <th>可信度</th>
          <th>申请人</th>
          <th>申请时间</th>
          <th>操作</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="order in pendingOrders" :key="order.id">
          <td>{{ order.order_number }}</td>
          <td>{{ getExperimentName(order.experiment_id) }}</td>
          <td>
            <n-tag :type="credibilityType(order.credibility_score)" size="small">
              {{ order.credibility_score?.toFixed(1) || '-' }}
            </n-tag>
          </td>
          <td>{{ order.requested_by }}</td>
          <td>{{ formatDateTime(order.created_at) }}</td>
          <td>
            <n-space>
              <n-button type="success" size="tiny" @click="handleApprove(order.id)">
                通过
              </n-button>
              <n-button type="error" size="tiny" @click="handleReject(order.id)">
                驳回
              </n-button>
            </n-space>
          </td>
        </tr>
      </tbody>
    </n-table>

    <n-empty v-else description="暂无待审批冻结单" />
  </n-card>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { NCard, NTable, NTag, NButton, NEmpty, NSpace, useMessage } from 'naive-ui'
import { useFreezeOrderStore, useExperimentStore } from '@/stores'
import type { FreezeOrder } from '@/types'
import dayjs from 'dayjs'

const message = useMessage()
const freezeOrderStore = useFreezeOrderStore()
const experimentStore = useExperimentStore()

const pendingOrders = ref<FreezeOrder[]>([])

const fetchPendingOrders = async () => {
  await freezeOrderStore.fetchPendingFreezeOrders()
  pendingOrders.value = freezeOrderStore.freezeOrders
}

const getExperimentName = (experimentId: number) => {
  const exp = experimentStore.experiments.find(e => e.id === experimentId)
  return exp?.name || `实验#${experimentId}`
}

const credibilityType = (score?: number) => {
  if (!score) return 'default'
  if (score >= 80) return 'success'
  if (score >= 60) return 'warning'
  return 'error'
}

const formatDateTime = (date: string) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

const handleApprove = async (orderId: number) => {
  try {
    await freezeOrderStore.approveFreezeOrder(orderId, '审批人')
    message.success('审批通过')
    await fetchPendingOrders()
  } catch {
    message.error('审批失败')
  }
}

const handleReject = async (orderId: number) => {
  try {
    await freezeOrderStore.rejectFreezeOrder(orderId, '审批人', '不符合冻结条件')
    message.success('已驳回')
    await fetchPendingOrders()
  } catch {
    message.error('驳回失败')
  }
}

onMounted(async () => {
  await experimentStore.fetchExperiments()
  await fetchPendingOrders()
})
</script>
