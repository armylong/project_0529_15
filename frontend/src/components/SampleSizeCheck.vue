<template>
  <n-card title="样本量校验" :bordered="false" size="small">
    <n-table :bordered="false" :single-line="false" size="small">
      <thead>
        <tr>
          <th>分组</th>
          <th>样本量</th>
          <th>曝光量</th>
          <th>转化数</th>
          <th>转化率</th>
          <th>均值</th>
          <th>标准差</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="stat in sampleStats" :key="stat.id">
          <td>
            <n-tag :type="stat.group_name === 'control' ? 'info' : 'success'" size="small">
              {{ stat.group_name === 'control' ? '对照组' : '实验组' }}
            </n-tag>
          </td>
          <td>{{ stat.sample_size.toLocaleString() }}</td>
          <td>{{ stat.exposure_count.toLocaleString() }}</td>
          <td>{{ stat.conversion_count.toLocaleString() }}</td>
          <td>{{ (stat.conversion_rate * 100).toFixed(2) }}%</td>
          <td>{{ stat.mean_value?.toFixed(4) || '-' }}</td>
          <td>{{ stat.std_value?.toFixed(4) || '-' }}</td>
        </tr>
      </tbody>
    </n-table>

    <n-alert v-if="!sampleStats.length" type="warning" style="margin-top: 12px;">
      暂无样本统计数据
    </n-alert>

    <n-divider>样本量状态</n-divider>

    <n-space vertical>
      <n-progress
        type="line"
        :percentage="achievementRate"
        :indicator-text-color="achievementColor"
        :color="achievementColor"
        :height="20"
      >
        <template #default>
          {{ achievementRate.toFixed(1) }}% (样本量达成)
        </template>
      </n-progress>

      <n-alert v-if="achievementRate < 80" type="error" title="样本量不足">
        当前样本量低于最小阈值的80%，建议暂不冻结结论。
      </n-alert>
    </n-space>
  </n-card>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { NCard, NTable, NTag, NProgress, NAlert, NDivider, NSpace } from 'naive-ui'
import type { SampleStatistics, ExperimentVersion } from '@/types'

const props = defineProps<{
  sampleStats: SampleStatistics[]
  version?: ExperimentVersion | null
}>()

const achievementRate = computed(() => {
  if (!props.version || !props.version.min_sample_size) return 0
  const totalSample = props.sampleStats.reduce((sum, s) => sum + s.sample_size, 0)
  return Math.min((totalSample / props.version.min_sample_size) * 100, 100)
})

const achievementColor = computed(() => {
  if (achievementRate.value >= 100) return '#18a058'
  if (achievementRate.value >= 80) return '#f0a020'
  return '#d03050'
})
</script>
