<template>
  <n-card title="可信度评分" :bordered="false" class="credibility-card">
    <n-space vertical>
      <n-progress
        type="line"
        :percentage="credibilityScore?.final_score || 0"
        :indicator-text-color="scoreColor"
        :color="scoreColor"
        :height="24"
        :border-radius="12"
      >
        <template #-default>
          <span style="color: white; font-weight: bold;">
            {{ credibilityScore?.final_score?.toFixed(1) || 0 }}分
          </span>
        </template>
      </n-progress>

      <n-descriptions :column="2" label-placement="left" size="small">
        <n-descriptions-item label="样本量达成率">
          {{ ((credibilityScore?.sample_achievement_rate || 0) * 100).toFixed(1) }}%
        </n-descriptions-item>
        <n-descriptions-item label="指标一致性">
          {{ ((credibilityScore?.metric_consistency || 0) * 100).toFixed(1) }}%
        </n-descriptions-item>
        <n-descriptions-item label="观察周期">
          {{ credibilityScore?.observation_days || 0 }}天
        </n-descriptions-item>
        <n-descriptions-item label="异常事件数">
          <n-tag v-if="(credibilityScore?.anomaly_count || 0) > 0" type="error" size="small">
            {{ credibilityScore?.anomaly_count }}个
          </n-tag>
          <span v-else>{{ credibilityScore?.anomaly_count || 0 }}个</span>
        </n-descriptions-item>
        <n-descriptions-item label="提前停止折扣">
          <n-tag v-if="(credibilityScore?.early_stop_discount || 0) > 0" type="warning" size="small">
            -{{ ((credibilityScore?.early_stop_discount || 0) * 100).toFixed(0) }}%
          </n-tag>
          <span v-else>无</span>
        </n-descriptions-item>
      </n-descriptions>

      <n-divider>评分因素</n-divider>

      <n-space vertical size="small">
        <div class="factor-item">
          <span>样本量得分</span>
          <n-progress type="line" :percentage="(credibilityScore?.factors?.sample_score || 0)" :height="16" />
        </div>
        <div class="factor-item">
          <span>一致性得分</span>
          <n-progress type="line" :percentage="(credibilityScore?.factors?.consistency_score || 0)" :height="16" />
        </div>
        <div class="factor-item">
          <span>观察周期得分</span>
          <n-progress type="line" :percentage="(credibilityScore?.factors?.observation_score || 0)" :height="16" />
        </div>
      </n-space>
    </n-space>
  </n-card>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { NCard, NSpace, NProgress, NDescriptions, NDescriptionsItem, NDivider, NTag } from 'naive-ui'
import type { CredibilityScore } from '@/types'

const props = defineProps<{
  credibilityScore: CredibilityScore | null
}>()

const scoreColor = computed(() => {
  const score = props.credibilityScore?.final_score || 0
  if (score >= 80) return '#18a058'
  if (score >= 60) return '#f0a020'
  return '#d03050'
})
</script>

<style scoped>
.credibility-card {
  margin-bottom: 16px;
}

.factor-item {
  display: flex;
  align-items: center;
  gap: 12px;
}

.factor-item span {
  width: 100px;
  font-size: 12px;
  color: #666;
}
</style>
