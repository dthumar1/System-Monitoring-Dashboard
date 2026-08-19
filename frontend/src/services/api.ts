import axios from 'axios';
import { CurrentMetrics, MetricsResponse, HealthStatus, ChartDataResponse } from '../types';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const apiService = {
  async getHealth(): Promise<HealthStatus> {
    const response = await api.get<HealthStatus>('/health');
    return response.data;
  },

  async getCurrentMetrics(): Promise<CurrentMetrics> {
    const response = await api.get<CurrentMetrics>('/api/v1/metrics/current');
    return response.data;
  },

  async getMetricsHistory(limit: number = 100, hours: number = 24): Promise<MetricsResponse> {
    const response = await api.get<MetricsResponse>('/api/v1/metrics/history', {
      params: { limit, hours },
    });
    return response.data;
  },

  async getCpuHistory(limit: number = 100, hours: number = 24): Promise<ChartDataResponse> {
    const response = await api.get<ChartDataResponse>('/api/v1/metrics/cpu', {
      params: { limit, hours },
    });
    return response.data;
  },

  async getMemoryHistory(limit: number = 100, hours: number = 24): Promise<ChartDataResponse> {
    const response = await api.get<ChartDataResponse>('/api/v1/metrics/memory', {
      params: { limit, hours },
    });
    return response.data;
  },

  async getDiskHistory(limit: number = 100, hours: number = 24): Promise<ChartDataResponse> {
    const response = await api.get<ChartDataResponse>('/api/v1/metrics/disk', {
      params: { limit, hours },
    });
    return response.data;
  },
};
