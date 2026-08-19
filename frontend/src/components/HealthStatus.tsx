import React from 'react';
import { HealthStatus } from '../types';
import { getHealthColor, formatDateTime } from '../utils/formatting';

interface HealthStatusProps {
  health: HealthStatus;
}

const HealthStatusComponent: React.FC<HealthStatusProps> = ({ health }) => {
  const colorClass = getHealthColor(health.status);
  
  return (
    <div className="bg-white rounded-lg shadow-md p-6 border border-gray-200">
      <div className="flex items-center justify-between">
        <div>
          <h3 className="text-lg font-semibold text-gray-700 mb-2">System Health</h3>
          <p className={`text-2xl font-bold ${colorClass}`}>
            {health.status.toUpperCase()}
          </p>
        </div>
        <div className="text-right">
          <p className="text-sm text-gray-500">Database</p>
          <p className={`text-lg font-semibold ${health.database_connected ? 'text-green-500' : 'text-red-500'}`}>
            {health.database_connected ? 'Connected' : 'Disconnected'}
          </p>
        </div>
      </div>
      <p className="text-xs text-gray-400 mt-4">
        Last checked: {formatDateTime(health.timestamp)}
      </p>
    </div>
  );
};

export default HealthStatusComponent;
