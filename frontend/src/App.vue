<template>
  <n-config-provider>
    <n-layout>
      <n-layout-header>
        <n-menu
          v-model:expanded-keys="expandedKeys"
          v-model:value="activeKey"
          mode="horizontal"
          :options="menuOptions"
          @update:value="handleMenuChange"
        />
      </n-layout-header>
      <n-layout-content style="padding: 16px; min-height: calc(100vh - 60px);">
        <router-view />
      </n-layout-content>
    </n-layout>
  </n-config-provider>
</template>

<script setup lang="ts">
import { ref, h } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { NConfigProvider, NLayout, NLayoutHeader, NLayoutContent, NMenu } from 'naive-ui'
import type { MenuOption } from 'naive-ui'

const router = useRouter()
const route = useRoute()

const expandedKeys = ref<string[]>([])
const activeKey = ref<string>(route.name as string || 'Dashboard')

const renderMenuLabel = (label: string) => label

const menuOptions: MenuOption[] = [
  {
    label: () => h('span', { onClick: () => router.push('/') }, '首页'),
    key: 'Dashboard'
  },
  {
    label: () => h('span', { onClick: () => router.push('/experiments') }, '实验列表'),
    key: 'ExperimentsList'
  },
  {
    label: () => h('span', { onClick: () => router.push('/statistics') }, '统计页'),
    key: 'Statistics'
  }
]

const handleMenuChange = (key: string) => {
  activeKey.value = key
}
</script>

<style>
body {
  margin: 0;
  padding: 0;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
}
</style>
