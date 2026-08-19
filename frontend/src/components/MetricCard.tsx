import React from 'react';
import { formatPercentage, getUsageColor, getUsageBgColor } from '../utils/formatting';

interface MetricCardProps {
  title: string;
  value: number;
  unit: string;
  icon: React.ReactNode;
}

const MetricCard: React.FC<MetricCardProps> = ({ title, value, unit, icon }) => {
  const colorClass = getUsageColor(value);
  const bgColorClass = getUsageBgColor(value);
  
  return (
    <div className="bg-white rounded-lg shadow-md p-6 border border-gray-200">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-lg font-semibold text-gray-700">{title}</h3>
        <div className={`text-2xl ${colorClass}`}>
          {icon}
        </div>
      </div>
      <div className="flex items-end justify-between">
        <div>
          <p className={`text-3xl font-bold ${colorClass}`}>
            {formatPercentage(value)}
          </p>
          <p className="text-sm text-gray-500 mt-1">{unit}</p>
        </div>
        <div className="w-24 h-2 bg-gray-200 rounded-full overflow-hidden">
          <div
            className={`h-full ${bgColorClass} transition-all duration-300`}
            style={{ width: `${value}%` }}
          />
        </div>
      </div>
    </div>
  );
};

export default MetricCard;
