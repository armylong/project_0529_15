import { describe, it, expect } from 'vitest'
import { mount } from '@vue/test-utils'
import { createPinia } from 'pinia'
import StatisticsOverview from '../../src/components/StatisticsOverview.vue'
import { NCard, NStatistic } from 'naive-ui'

describe('StatisticsOverview', () => {
  it('renders statistics correctly', () => {
    const mockStatistics = {
      total_experiments: 10,
      pending_review: 3,
      frozen: 5,
      released: 2,
      early_stop_count: 1,
      anomaly_events_count: 2,
      avg_credibility_score: 85.5
    }

    const pinia = createPinia()
    const wrapper = mount(StatisticsOverview, {
      props: { statistics: mockStatistics },
      global: {
        plugins: [pinia]
      }
    })

    expect(wrapper.findComponent(NCard).exists()).toBe(true)
  })
})
