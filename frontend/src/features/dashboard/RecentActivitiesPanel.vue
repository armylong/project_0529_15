<template>
  <n-card title="最近活动" :bordered="false">
    <n-tabs type="line" animated>
      <n-tab-pane name="comments" tab="最新评审意见">
        <n-timeline v-if="recentComments.length">
          <n-timeline-item
            v-for="comment in recentComments"
            :key="comment.id"
            type="success"
            :title="comment.reviewer"
            :content="comment.content"
            :time="formatDateTime(comment.created_at)"
          />
        </n-timeline>
        <n-empty v-else description="暂无评审意见" />
      </n-tab-pane>
      <n-tab-pane name="anomalies" tab="异常事件">
        <n-list v-if="recentAnomalies.length">
          <n-list-item v-for="anomaly in recentAnomalies" :key="anomaly.id">
            <n-thing
              :title="anomaly.anomaly_type"
              :description="anomaly.description"
            >
              <template #header-extra>
                <n-tag :type="anomaly.is_resolved ? 'success' : 'error'" size="small">
                  {{ anomaly.is_resolved ? '已解决' : '未解决' }}
                </n-tag>
              </template>
            </n-thing>
          </n-list-item>
        </n-list>
        <n-empty v-else description="暂无异常事件" />
      </n-tab-pane>
    </n-tabs>
  </n-card>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { NCard, NTabs, NTabPane, NTimeline, NTimelineItem, NList, NListItem, NThing, NTag, NEmpty } from 'naive-ui'
import { reviewCommentApi, anomalyEventApi } from '@/services'
import type { ReviewComment, AnomalyEvent } from '@/types'
import dayjs from 'dayjs'

const recentComments = ref<ReviewComment[]>([])
const recentAnomalies = ref<AnomalyEvent[]>([])

const formatDateTime = (date: string) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

onMounted(async () => {
  try {
    recentComments.value = await reviewCommentApi.getAll({ limit: 5 })
    recentAnomalies.value = await anomalyEventApi.getAll({ limit: 5 })
  } catch (e) {
    console.error('Failed to fetch recent activities:', e)
  }
})
</script>
