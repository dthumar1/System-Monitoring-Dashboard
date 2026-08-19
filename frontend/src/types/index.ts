export interface Metric {
  id: number;
  timestamp: string;
  cpu_usage: number;
  memory_usage: number;
  disk_usage: number;
  uptime: number;
  process_count: number;
}

export interface CurrentMetrics {
  cpu_usage: number;
  memory_usage: number;
  disk_usage: number;
  uptime: number;
  process_count: number;
  timestamp: string;
}

export interface HealthStatus {
  status: string;
  timestamp: string;
  database_connected: boolean;
}

export interface HistoryData {
  timestamp: string;
  value: number;
}

export interface MetricsResponse {
  metrics: Metric[];
  total_count: number;
}

export interface ChartDataResponse {
  data: HistoryData[];
}
