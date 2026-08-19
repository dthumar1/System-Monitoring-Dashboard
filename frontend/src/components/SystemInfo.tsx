import React from 'react';
import { formatUptime } from '../utils/formatting';

interface SystemInfoProps {
  uptime: number;
  processCount: number;
}

const SystemInfo: React.FC<SystemInfoProps> = ({ uptime, processCount }) => {
  return (
    <div className="bg-white rounded-lg shadow-md p-6 border border-gray-200">
      <h3 className="text-lg font-semibold text-gray-700 mb-4">System Information</h3>
      <div className="space-y-3">
        <div className="flex justify-between items-center">
          <span className="text-gray-600">Uptime</span>
          <span className="font-semibold text-gray-800">{formatUptime(uptime)}</span>
        </div>
        <div className="flex justify-between items-center">
          <span className="text-gray-600">Running Processes</span>
          <span className="font-semibold text-gray-800">{processCount}</span>
        </div>
      </div>
    </div>
  );
};

export default SystemInfo;
