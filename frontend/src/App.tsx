import React, { useState, useEffect } from 'react';
import { apiService } from './services/api';
import { CurrentMetrics, HealthStatus, HistoryData } from './types';
import MetricCard from './components/MetricCard';
import HealthStatusComponent from './components/HealthStatus';
import SystemInfo from './components/SystemInfo';
import MetricChart from './components/MetricChart';

// Simple SVG icons
const CpuIcon = () => (
  <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 3v2m6-2v2M9 19v2m6-2v2M5 9H3m2 6H3m18-6h-2m2 6h-2M7 19h10a2 2 0 002-2V7a2 2 0 00-2-2H7a2 2 0 00-2 2v10a2 2 0 002 2zM9 9h6v6H9V9z" />
  </svg>
);

const MemoryIcon = () => (
  <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10" />
  </svg>
);

const DiskIcon = () => (
  <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 7v10c0 2.21 3.582 4 8 4s8-1.79 8-4V7M4 7c0 2.21 3.582 4 8 4s8-1.79 8-4M4 7c0-2.21 3.582-4 8-4s8 1.79 8 4m0 5c0 2.21-3.582 4-8 4s-8-1.79-8-4" />
  </svg>
);

function App() {
  const [currentMetrics, setCurrentMetrics] = useState<CurrentMetrics | null>(null);
  const [health, setHealth] = useState<HealthStatus | null>(null);
  const [cpuHistory, setCpuHistory] = useState<HistoryData[]>([]);
  const [memoryHistory, setMemoryHistory] = useState<HistoryData[]>([]);
  const [diskHistory, setDiskHistory] = useState<HistoryData[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchData = async () => {
    try {
      setError(null);
      const [healthData, currentData, cpuData, memoryData, diskData] = await Promise.all([
        apiService.getHealth(),
        apiService.getCurrentMetrics(),
        apiService.getCpuHistory(50, 1),
        apiService.getMemoryHistory(50, 1),
        apiService.getDiskHistory(50, 1),
      ]);

      setHealth(healthData);
      setCurrentMetrics(currentData);
      setCpuHistory(cpuData.data);
      setMemoryHistory(memoryData.data);
      setDiskHistory(diskData.data);
      setLoading(false);
    } catch (err) {
      console.error('Error fetching data:', err);
      setError('Failed to fetch data from server');
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 5000); // Refresh every 5 seconds
    return () => clearInterval(interval);
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-100 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-blue-500 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading dashboard...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-gray-100 flex items-center justify-center">
        <div className="bg-white p-8 rounded-lg shadow-md">
          <h2 className="text-2xl font-bold text-red-500 mb-4">Error</h2>
          <p className="text-gray-600">{error}</p>
          <button
            onClick={fetchData}
            className="mt-4 px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600"
          >
            Retry
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-100">
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 py-6">
          <h1 className="text-3xl font-bold text-gray-900">System Monitoring Dashboard</h1>
          <p className="text-gray-600 mt-1">Real-time system health monitoring</p>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 py-8">
        {/* Health Status */}
        <div className="mb-8">
          {health && <HealthStatusComponent health={health} />}
        </div>

        {/* Current Metrics */}
        {currentMetrics && (
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
            <MetricCard
              title="CPU Usage"
              value={currentMetrics.cpu_usage}
              unit="Usage"
              icon={<CpuIcon />}
            />
            <MetricCard
              title="Memory Usage"
              value={currentMetrics.memory_usage}
              unit="Usage"
              icon={<MemoryIcon />}
            />
            <MetricCard
              title="Disk Usage"
              value={currentMetrics.disk_usage}
              unit="Usage"
              icon={<DiskIcon />}
            />
          </div>
        )}

        {/* System Information */}
        {currentMetrics && (
          <div className="mb-8">
            <SystemInfo
              uptime={currentMetrics.uptime}
              processCount={currentMetrics.process_count}
            />
          </div>
        )}

        {/* Historical Charts */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <MetricChart
            title="CPU Usage History"
            data={cpuHistory}
            color="#3b82f6"
            unit="CPU"
          />
          <MetricChart
            title="Memory Usage History"
            data={memoryHistory}
            color="#10b981"
            unit="Memory"
          />
          <MetricChart
            title="Disk Usage History"
            data={diskHistory}
            color="#f59e0b"
            unit="Disk"
          />
        </div>
      </main>

      <footer className="bg-white border-t mt-8">
        <div className="max-w-7xl mx-auto px-4 py-6 text-center text-gray-600">
          <p>System Monitoring Dashboard v1.0.0</p>
        </div>
      </footer>
    </div>
  );
}

export default App;
