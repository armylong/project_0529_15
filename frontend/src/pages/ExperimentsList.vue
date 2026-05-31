<template>
  <div class="experiments-list">
    <n-h1>实验列表</n-h1>

    <n-space vertical>
      <n-space>
        <n-select
          v-model:value="filterStatus"
          :options="statusOptions"
          placeholder="筛选状态"
          clearable
          style="width: 200px"
        />
        <n-button type="primary" @click="handleSearch">搜索</n-button>
        <n-button @click="handleReset">重置</n-button>
      </n-space>

      <n-table :bordered="false" :single-line="false" size="small">
        <thead>
          <tr>
            <th>ID</th>
            <th>实验名称</th>
            <th>负责人</th>
            <th>团队</th>
            <th>状态</th>
            <th>开始日期</th>
            <th>计划周期</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="exp in experiments" :key="exp.id">
            <td>{{ exp.id }}</td>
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
              <n-button type="primary" size="tiny" @click="handleView(exp.id)">
                查看
              </n-button>
            </td>
          </tr>
        </tbody>
      </n-table>

      <n-pagination
        v-model:page="currentPage"
        :page-count="totalPages"
        @update:page="handlePageChange"
      />
    </n-space>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { NH1, NSpace, NSelect, NButton, NTable, NTag, NPagination, useMessage } from 'naive-ui'
import { useExperimentStore } from '@/stores'
import type { ExperimentStatus } from '@/types'
import dayjs from 'dayjs'

const router = useRouter()
const message = useMessage()
const experimentStore = useExperimentStore()

const filterStatus = ref<ExperimentStatus | null>(null)
const currentPage = ref(1)
const pageSize = 20

const experiments = ref(experimentStore.experiments)
const totalPages = ref(1)

const statusOptions = [
  { label: '草稿', value: 'draft' },
  { label: '进行中', value: 'running' },
  { label: '已暂停', value: 'paused' },
  { label: '提前停止', value: 'stopped_early' },
  { label: '已完成', value: 'completed' },
  { label: '已冻结', value: 'frozen' },
  { label: '已发布', value: 'released' }
]

const statusType = (status: ExperimentStatus) => {
  const map: Record<ExperimentStatus, string> = {
    draft: 'default',
    running: 'info',
    paused: 'warning',
    stopped_early: 'warning',
    completed: 'success',
    frozen: 'success',
    released: 'success'
  }
  return map[status] as any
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

const fetchExperiments = async () => {
  try {
    await experimentStore.fetchExperiments({
      skip: (currentPage.value - 1) * pageSize,
      limit: pageSize,
      status: filterStatus.value || undefined
    })
    experiments.value = experimentStore.experiments
    totalPages.value = Math.ceil(experimentStore.experiments.length / pageSize) || 1
  } catch {
    message.error('获取实验列表失败')
  }
}

const handleSearch = () => {
  currentPage.value = 1
  fetchExperiments()
}

const handleReset = () => {
  filterStatus.value = null
  handleSearch()
}

const handlePageChange = (page: number) => {
  currentPage.value = page
  fetchExperiments()
}

const handleView = (id: number) => {
  router.push(`/experiments/${id}`)
}

onMounted(() => {
  fetchExperiments()
})
</script>

<style scoped>
.experiments-list {
  padding: 16px;
}
</style>
