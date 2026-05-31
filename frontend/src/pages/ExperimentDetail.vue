<template>
  <div class="experiment-detail">
    <n-space vertical>
      <n-button @click="goBack">返回</n-button>

      <experiment-summary :experiment="experimentStore.currentExperiment" />

      <n-grid :cols="2" :x-gap="16">
        <n-gi>
          <credibility-score-card :credibility-score="detailStore.credibilityScore" />
        </n-gi>
        <n-gi>
          <sample-size-check
            :sample-stats="detailStore.sampleStats"
            :version="latestVersion"
          />
        </n-gi>
      </n-grid>

      <version-info :versions="detailStore.versions" />

      <metric-definition-table :metrics="detailStore.metrics" />

      <anomaly-event-list
        :anomaly-events="detailStore.anomalyEvents"
        @resolve="handleResolveAnomaly"
      />

      <review-comment-list
        :review-comments="detailStore.reviewComments"
        @add-comment="handleAddComment"
      />

      <freeze-order-panel
        :experiment="experimentStore.currentExperiment"
        :freeze-order="currentFreezeOrder"
        @freeze="handleFreeze"
        @approve="handleApprove"
        @reject="handleReject"
        @add-note="handleAddNote"
      />

      <release-relation-list
        v-if="currentFreezeOrder"
        :release-relations="releaseRelations"
        :freeze-order="currentFreezeOrder"
      />
    </n-space>

    <n-modal v-model:show="showFreezeDialog" preset="card" title="申请冻结结论" style="width: 500px;">
      <n-form :model="freezeFormData" label-placement="left">
        <n-form-item label="申请人">
          <n-input v-model:value="freezeFormData.requested_by" placeholder="请输入申请人姓名" />
        </n-form-item>
        <n-form-item label="冻结理由">
          <n-input v-model:value="freezeFormData.freeze_reason" type="textarea" placeholder="请输入冻结理由" />
        </n-form-item>
      </n-form>
      <template #footer>
        <n-space justify="end">
          <n-button @click="showFreezeDialog = false">取消</n-button>
          <n-button type="primary" @click="submitFreeze">提交</n-button>
        </n-space>
      </template>
    </n-modal>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, reactive } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useMessage, NSpace, NButton, NGrid, NGi, NModal, NForm, NFormItem, NInput } from 'naive-ui'
import {
  useExperimentStore,
  useExperimentDetailStore,
  useFreezeOrderStore
} from '@/stores'
import { releaseRelationApi } from '@/services'
import {
  ExperimentSummary,
  CredibilityScoreCard,
  VersionInfo,
  MetricDefinitionTable,
  SampleSizeCheck,
  AnomalyEventList,
  ReviewCommentList,
  FreezeOrderPanel,
  ReleaseRelationList
} from '@/components'
import type { ReleaseRelation } from '@/types'

const route = useRoute()
const router = useRouter()
const message = useMessage()

const experimentStore = useExperimentStore()
const detailStore = useExperimentDetailStore()
const freezeOrderStore = useFreezeOrderStore()

const releaseRelations = ref<ReleaseRelation[]>([])
const showFreezeDialog = ref(false)
const freezeFormData = reactive({
  requested_by: '',
  freeze_reason: ''
})

const latestVersion = computed(() => {
  if (!detailStore.versions.length) return null
  return detailStore.versions[detailStore.versions.length - 1]
})

const currentFreezeOrder = computed(() => {
  if (!freezeOrderStore.freezeOrders.length) return null
  return freezeOrderStore.freezeOrders[0]
})

const goBack = () => {
  router.back()
}

const loadExperimentDetail = async (id: number) => {
  await Promise.all([
    experimentStore.fetchExperimentById(id),
    detailStore.fetchVersionsByExperimentId(id),
    detailStore.fetchMetricsByExperimentId(id),
    detailStore.fetchAnomalyEventsByExperimentId(id),
    detailStore.fetchReviewCommentsByExperimentId(id),
    detailStore.fetchCredibilityScore(id),
    freezeOrderStore.fetchFreezeOrders()
  ])

  if (latestVersion.value) {
    await detailStore.fetchSampleStatsByVersionId(latestVersion.value.id)
  }

  if (currentFreezeOrder.value) {
    releaseRelations.value = await releaseRelationApi.getByFreezeOrderId(currentFreezeOrder.value.id)
  }
}

const handleResolveAnomaly = async (eventId: number) => {
  try {
    await detailStore.resolveAnomalyEvent(eventId, '已排查并确认')
    message.success('已标记为解决')
  } catch {
    message.error('操作失败')
  }
}

const handleAddComment = async (data: { reviewer: string; content: string; role?: string; comment_type?: string; is_approved?: boolean | null }) => {
  const experimentId = Number(route.params.id)
  try {
    await detailStore.createReviewComment({
      experiment_id: experimentId,
      ...data
    })
    message.success('评论已添加')
  } catch {
    message.error('添加评论失败')
  }
}

const handleFreeze = () => {
  showFreezeDialog.value = true
}

const submitFreeze = async () => {
  const experimentId = Number(route.params.id)
  try {
    await freezeOrderStore.createFreezeOrder({
      experiment_id: experimentId,
      ...freezeFormData
    })
    message.success('冻结单已创建')
    showFreezeDialog.value = false
    await loadExperimentDetail(experimentId)
  } catch {
    message.error('创建冻结单失败')
  }
}

const handleApprove = async (approvedBy: string) => {
  if (!currentFreezeOrder.value) return
  try {
    await freezeOrderStore.approveFreezeOrder(currentFreezeOrder.value.id, approvedBy)
    message.success('审批通过')
    await loadExperimentDetail(Number(route.params.id))
  } catch {
    message.error('审批失败')
  }
}

const handleReject = async (approvedBy: string, note?: string) => {
  if (!currentFreezeOrder.value) return
  try {
    await freezeOrderStore.rejectFreezeOrder(currentFreezeOrder.value.id, approvedBy, note)
    message.success('已驳回')
    await loadExperimentDetail(Number(route.params.id))
  } catch {
    message.error('驳回失败')
  }
}

const handleAddNote = async (note: string) => {
  if (!currentFreezeOrder.value) return
  try {
    await freezeOrderStore.addNoteToFreezeOrder(currentFreezeOrder.value.id, note)
    message.success('备注已追加')
    await loadExperimentDetail(Number(route.params.id))
  } catch {
    message.error('追加备注失败')
  }
}

onMounted(() => {
  const id = Number(route.params.id)
  loadExperimentDetail(id)
})
</script>

<style scoped>
.experiment-detail {
  padding: 16px;
}
</style>
