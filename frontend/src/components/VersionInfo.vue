<template>
  <n-card title="版本详情" :bordered="false" size="small">
    <n-tabs type="line" animated>
      <n-tab-pane v-for="version in versions" :key="version.id" :name="version.version_number" :tab="version.version_number">
        <n-descriptions :column="2" label-placement="left" size="small">
          <n-descriptions-item label="版本号">{{ version.version_number }}</n-descriptions-item>
          <n-descriptions-item label="实验假设">{{ version.hypothesis || '-' }}</n-descriptions-item>
          <n-descriptions-item label="对照组比例">{{ (version.control_group_ratio * 100).toFixed(0) }}%</n-descriptions-item>
          <n-descriptions-item label="实验组比例">{{ (version.treatment_group_ratio * 100).toFixed(0) }}%</n-descriptions-item>
          <n-descriptions-item label="最小样本量">{{ version.min_sample_size }}</n-descriptions-item>
          <n-descriptions-item label="实际样本量">
            <n-tag :type="sampleSizeStatus(version).type" size="small">
              {{ version.actual_sample_size }} ({{ sampleSizeStatus(version).text }})
            </n-tag>
          </n-descriptions-item>
          <n-descriptions-item label="观察周期">{{ version.observation_days }}天</n-descriptions-item>
        </n-descriptions>
      </n-tab-pane>
    </n-tabs>
  </n-card>
</template>

<script setup lang="ts">
import { NCard, NTabs, NTabPane, NDescriptions, NDescriptionsItem, NTag } from 'naive-ui'
import type { ExperimentVersion } from '@/types'

defineProps<{
  versions: ExperimentVersion[]
}>()

const sampleSizeStatus = (version: ExperimentVersion) => {
  const rate = version.actual_sample_size / version.min_sample_size
  if (rate >= 1) return { type: 'success' as const, text: '达标' }
  if (rate >= 0.8) return { type: 'warning' as const, text: '接近' }
  return { type: 'error' as const, text: '不足' }
}
</script>
