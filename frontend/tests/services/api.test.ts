import { describe, it, expect } from 'vitest'
import axios from 'axios'
import MockAdapter from 'axios-mock-adapter'

const api = axios.create({
  baseURL: '/api/v1',
  timeout: 30000
})

const mock = new MockAdapter(api)

describe('API Integration', () => {
  it('fetches experiments list', async () => {
    const mockData = [
      { id: 1, name: '实验1', owner: '张三', status: 'completed' },
      { id: 2, name: '实验2', owner: '李四', status: 'running' }
    ]

    mock.onGet('/experiments').reply(200, mockData)

    const response = await api.get('/experiments')
    expect(response.data).toHaveLength(2)
    expect(response.data[0].name).toBe('实验1')
  })

  it('fetches single experiment', async () => {
    const mockData = { id: 1, name: '实验1', owner: '张三', status: 'completed' }

    mock.onGet('/experiments/1').reply(200, mockData)

    const response = await api.get('/experiments/1')
    expect(response.data.id).toBe(1)
    expect(response.data.name).toBe('实验1')
  })

  it('fetches credibility score', async () => {
    const mockData = {
      score: 85.5,
      factors: {
        sample_achievement_rate: 0.9,
        metric_consistency: 0.85,
        observation_days: 14
      },
      sample_achievement_rate: 0.9,
      anomaly_count: 1,
      metric_consistency: 0.85,
      observation_days: 14,
      early_stop_discount: 0,
      final_score: 85.5
    }

    mock.onGet('/credibility/1').reply(200, mockData)

    const response = await api.get('/credibility/1')
    expect(response.data.score).toBe(85.5)
    expect(response.data.factors.sample_achievement_rate).toBe(0.9)
  })

  it('fetches statistics', async () => {
    const mockData = {
      total_experiments: 10,
      pending_review: 3,
      frozen: 5,
      released: 2,
      early_stop_count: 1,
      anomaly_events_count: 2,
      avg_credibility_score: 85.5
    }

    mock.onGet('/statistics').reply(200, mockData)

    const response = await api.get('/statistics')
    expect(response.data.total_experiments).toBe(10)
    expect(response.data.pending_review).toBe(3)
  })
})
