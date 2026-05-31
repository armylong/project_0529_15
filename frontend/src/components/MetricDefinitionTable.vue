<template>
  <n-card title="指标口径" :bordered="false" size="small">
    <n-tabs type="line" animated>
      <n-tab-pane name="all" tab="全部">
        <n-table :bordered="false" :single-line="false" size="small">
          <thead>
            <tr>
              <th>指标名称</th>
              <th>指标代码</th>
              <th>类型</th>
              <th>方向</th>
              <th>基线值</th>
              <th>预期变化</th>
              <th>聚合方式</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="metric in metrics" :key="metric.id">
              <td>{{ metric.name }}</td>
              <td><code>{{ metric.code }}</code></td>
              <td>
                <n-tag :type="metricTypeColor(metric.metric_type)" size="small">
                  {{ metricTypeText(metric.metric_type) }}
                </n-tag>
              </td>
              <td>
                <n-tag :type="metricDirectionColor(metric.direction)" size="small">
                  {{ metricDirectionText(metric.direction) }}
                </n-tag>
              </td>
              <td>{{ metric.baseline_value?.toFixed(4) || '-' }}</td>
              <td>
                <span :class="changeClass(metric.expected_change)">
                  {{ formatChange(metric.expected_change) }}
                </span>
              </td>
              <td>{{ metric.aggregation_method || '-' }}</td>
            </tr>
          </tbody>
        </n-table>
      </n-tab-pane>
      <n-tab-pane name="core" tab="核心指标">
        <n-table :bordered="false" :single-line="false" size="small">
          <thead>
            <tr>
              <th>指标名称</th>
              <th>指标代码</th>
              <th>方向</th>
              <th>基线值</th>
              <th>预期变化</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="metric in coreMetrics" :key="metric.id">
              <td>{{ metric.name }}</td>
              <td><code>{{ metric.code }}</code></td>
              <td>
                <n-tag :type="metricDirectionColor(metric.direction)" size="small">
                  {{ metricDirectionText(metric.direction) }}
                </n-tag>
              </td>
              <td>{{ metric.baseline_value?.toFixed(4) || '-' }}</td>
              <td>
                <span :class="changeClass(metric.expected_change)">
                  {{ formatChange(metric.expected_change) }}
                </span>
              </td>
            </tr>
          </tbody>
        </n-table>
      </n-tab-pane>
      <n-tab-pane name="guardrail" tab="护栏指标">
        <n-table :bordered="false" :single-line="false" size="small">
          <thead>
            <tr>
              <th>指标名称</th>
              <th>指标代码</th>
              <th>方向</th>
              <th>基线值</th>
              <th>预期变化</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="metric in guardrailMetrics" :key="metric.id">
              <td>{{ metric.name }}</td>
              <td><code>{{ metric.code }}</code></td>
              <td>
                <n-tag :type="metricDirectionColor(metric.direction)" size="small">
                  {{ metricDirectionText(metric.direction) }}
                </n-tag>
              </td>
              <td>{{ metric.baseline_value?.toFixed(4) || '-' }}</td>
              <td>
                <span :class="changeClass(metric.expected_change)">
                  {{ formatChange(metric.expected_change) }}
                </span>
              </td>
            </tr>
          </tbody>
        </n-table>
      </n-tab-pane>
    </n-tabs>
  </n-card>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { NCard, NTabs, NTabPane, NTable, NTag } from 'naive-ui'
import type { MetricDefinition, MetricType, MetricDirection } from '@/types'

const props = defineProps<{
  metrics: MetricDefinition[]
}>()

const coreMetrics = computed(() => props.metrics.filter(m => m.metric_type === MetricType.CORE))
const guardrailMetrics = computed(() => props.metrics.filter(m => m.metric_type === MetricType.GUARDRAIL))

const metricTypeColor = (type: MetricType) => {
  switch (type) {
    case MetricType.CORE: return 'success'
    case MetricType.GUARDRAIL: return 'warning'
    default: return 'default'
  }
}

const metricTypeText = (type: MetricType) => {
  switch (type) {
    case MetricType.CORE: return '核心'
    case MetricType.GUARDRAIL: return '护栏'
    default: return '次级'
  }
}

const metricDirectionColor = (direction: MetricDirection) => {
  switch (direction) {
    case MetricDirection.POSITIVE: return 'success'
    case MetricDirection.NEGATIVE: return 'error'
    default: return 'default'
  }
}

const metricDirectionText = (direction: MetricDirection) => {
  switch (direction) {
    case MetricDirection.POSITIVE: return '正向'
    case MetricDirection.NEGATIVE: return '负向'
    default: return '中性'
  }
}

const formatChange = (change?: number) => {
  if (change === undefined || change === null) return '-'
  return change >= 0 ? `+${(change * 100).toFixed(1)}%` : `${(change * 100).toFixed(1)}%`
}

const changeClass = (change?: number) => {
  if (change === undefined || change === null) return ''
  return change >= 0 ? 'positive-change' : 'negative-change'
}
</script>

<style scoped>
code {
  background: #f5f5f5;
  padding: 2px 6px;
  border-radius: 4px;
  font-size: 12px;
}

.positive-change {
  color: #18a058;
}

.negative-change {
  color: #d03050;
}
</style>
