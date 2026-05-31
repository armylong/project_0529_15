import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'Dashboard',
    component: () => import('@/pages/Dashboard.vue')
  },
  {
    path: '/experiments',
    name: 'ExperimentsList',
    component: () => import('@/pages/ExperimentsList.vue')
  },
  {
    path: '/experiments/:id',
    name: 'ExperimentDetail',
    component: () => import('@/pages/ExperimentDetail.vue')
  },
  {
    path: '/statistics',
    name: 'Statistics',
    component: () => import('@/pages/StatisticsPage.vue')
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
