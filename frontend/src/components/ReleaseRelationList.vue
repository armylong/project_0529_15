<template>
  <n-card title="发布关联" :bordered="false" size="small">
    <template #header-extra>
      <n-button type="primary" size="small" @click="showCreateDialog = true" v-if="freezeOrder?.status === 'approved'">
        创建发布
      </n-button>
    </template>

    <n-table :bordered="false" :single-line="false" size="small" v-if="releaseRelations.length">
      <thead>
        <tr>
          <th>版本号</th>
          <th>发布渠道</th>
          <th>发布说明</th>
          <th>发布人</th>
          <th>发布时间</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="relation in releaseRelations" :key="relation.id">
          <td><n-tag size="small">{{ relation.release_version }}</n-tag></td>
          <td>{{ relation.release_channel || '-' }}</td>
          <td>{{ relation.release_note || '-' }}</td>
          <td>{{ relation.released_by || '-' }}</td>
          <td>{{ formatDateTime(relation.released_at) }}</td>
        </tr>
      </tbody>
    </n-table>

    <n-empty v-else description="暂无发布记录" />
  </n-card>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { NCard, NTable, NTag, NButton, NEmpty, NModal, NForm, NFormItem, NInput, NSpace } from 'naive-ui'
import type { ReleaseRelation, FreezeOrder } from '@/types'
import dayjs from 'dayjs'

const props = defineProps<{
  releaseRelations: ReleaseRelation[]
  freezeOrder: FreezeOrder | null
}>()

const emit = defineEmits<{
  create: [data: { freeze_order_id: number; release_version: string; release_channel?: string; release_note?: string; released_by?: string }]
}>()

const showCreateDialog = ref(false)

const formatDateTime = (date: string) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}
</script>
