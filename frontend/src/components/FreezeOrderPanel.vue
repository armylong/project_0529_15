<template>
  <n-card title="冻结结论" :bordered="false" size="small">
    <n-space vertical>
      <n-alert v-if="experiment?.status === 'frozen'" type="success" title="结论已冻结">
        此实验的结论已于 {{ formatDateTime(freezeOrder?.frozen_at) }} 冻结
      </n-alert>

      <n-alert v-else-if="experiment?.status === 'released'" type="info" title="实验已发布">
        此实验结论已进入发布流程
      </n-alert>

      <n-alert v-else-if="experiment?.is_early_stop" type="warning" title="实验提前停止">
        此实验提前停止，可信度可能受到影响
      </n-alert>

      <n-alert v-if="freezeOrder?.metric_conflict_flag" type="error" title="指标方向冲突警告">
        核心指标和护栏指标存在方向冲突，需要特别标记争议
      </n-alert>

      <n-descriptions :column="1" label-placement="left" size="small" v-if="freezeOrder">
        <n-descriptions-item label="冻结单号">{{ freezeOrder.order_number }}</n-descriptions-item>
        <n-descriptions-item label="状态">
          <n-tag :type="freezeStatusType(freezeOrder.status)" size="small">
            {{ freezeStatusText(freezeOrder.status) }}
          </n-tag>
        </n-descriptions-item>
        <n-descriptions-item label="可信度评分">{{ freezeOrder.credibility_score?.toFixed(1) || '-' }}分</n-descriptions-item>
        <n-descriptions-item label="样本达成率">{{ ((freezeOrder.sample_achievement_rate || 0) * 100).toFixed(1) }}%</n-descriptions-item>
        <n-descriptions-item label="异常事件数">{{ freezeOrder.anomaly_count }}个</n-descriptions-item>
        <n-descriptions-item label="申请理由">{{ freezeOrder.freeze_reason || '-' }}</n-descriptions-item>
        <n-descriptions-item label="备注">{{ freezeOrder.freeze_note || '-' }}</n-descriptions-item>
        <n-descriptions-item label="申请人">{{ freezeOrder.requested_by }}</n-descriptions-item>
        <n-descriptions-item label="审批人">{{ freezeOrder.approved_by || '-' }}</n-descriptions-item>
      </n-descriptions>

      <n-divider />

      <n-space>
        <n-button
          v-if="experiment?.status === 'completed' || experiment?.status === 'stopped_early'"
          type="primary"
          @click="handleFreeze"
          :disabled="!canFreeze"
        >
          申请冻结结论
        </n-button>

        <n-button
          v-if="freezeOrder?.status === 'pending'"
          type="success"
          @click="handleApprove"
        >
          审批通过
        </n-button>

        <n-button
          v-if="freezeOrder?.status === 'pending'"
          type="error"
          @click="handleReject"
        >
          审批驳回
        </n-button>

        <n-button
          v-if="freezeOrder?.status === 'approved'"
          type="info"
          @click="showNoteDialog = true"
        >
          追加备注
        </n-button>
      </n-space>

      <n-alert v-if="!canFreeze && (experiment?.status === 'completed' || experiment?.status === 'stopped_early')" type="error">
        样本量低于最小阈值的80%，不符合冻结条件
      </n-alert>
    </n-space>

    <n-modal v-model:show="showNoteDialog" preset="card" title="追加备注" style="width: 400px;">
      <n-input v-model:value="noteContent" type="textarea" placeholder="请输入备注内容" />
      <template #footer>
        <n-space justify="end">
          <n-button @click="showNoteDialog = false">取消</n-button>
          <n-button type="primary" @click="handleAddNote">确认</n-button>
        </n-space>
      </template>
    </n-modal>
  </n-card>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { NCard, NSpace, NAlert, NButton, NTag, NDescriptions, NDescriptionsItem, NDivider, NModal, NInput } from 'naive-ui'
import type { Experiment, FreezeOrder, FreezeStatus } from '@/types'
import dayjs from 'dayjs'

const props = defineProps<{
  experiment: Experiment | null
  freezeOrder: FreezeOrder | null
}>()

const emit = defineEmits<{
  freeze: []
  approve: [approvedBy: string]
  reject: [approvedBy: string, note?: string]
  addNote: [note: string]
}>()

const showNoteDialog = ref(false)
const noteContent = ref('')

const canFreeze = computed(() => {
  if (!props.freezeOrder) return true
  return (props.freezeOrder.sample_achievement_rate || 0) >= 0.8
})

const freezeStatusType = (status: FreezeStatus) => {
  switch (status) {
    case FreezeStatus.APPROVED: return 'success'
    case FreezeStatus.REJECTED: return 'error'
    default: return 'warning'
  }
}

const freezeStatusText = (status: FreezeStatus) => {
  switch (status) {
    case FreezeStatus.APPROVED: return '已审批'
    case FreezeStatus.REJECTED: return '已驳回'
    default: return '待审批'
  }
}

const formatDateTime = (date?: string) => {
  return date ? dayjs(date).format('YYYY-MM-DD HH:mm') : '-'
}

const handleFreeze = () => {
  emit('freeze')
}

const handleApprove = () => {
  emit('approve', '审批人')
}

const handleReject = () => {
  emit('reject', '审批人', '不符合冻结条件')
}

const handleAddNote = () => {
  emit('addNote', noteContent.value)
  showNoteDialog.value = false
  noteContent.value = ''
}
</script>
