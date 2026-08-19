export const formatPercentage = (value: number): string => {
  return `${value.toFixed(1)}%`;
};

export const formatUptime = (seconds: number): string => {
  const days = Math.floor(seconds / 86400);
  const hours = Math.floor((seconds % 86400) / 3600);
  const minutes = Math.floor((seconds % 3600) / 60);
  
  if (days > 0) {
    return `${days}d ${hours}h ${minutes}m`;
  } else if (hours > 0) {
    return `${hours}h ${minutes}m`;
  } else {
    return `${minutes}m`;
  }
};

export const formatTimestamp = (timestamp: string): string => {
  const date = new Date(timestamp);
  return date.toLocaleTimeString();
};

export const formatDateTime = (timestamp: string): string => {
  const date = new Date(timestamp);
  return date.toLocaleString();
};

export const getHealthColor = (status: string): string => {
  switch (status.toLowerCase()) {
    case 'healthy':
      return 'text-green-500';
    case 'unhealthy':
      return 'text-red-500';
    default:
      return 'text-yellow-500';
  }
};

export const getUsageColor = (percentage: number): string => {
  if (percentage < 50) return 'text-green-500';
  if (percentage < 75) return 'text-yellow-500';
  return 'text-red-500';
};

export const getUsageBgColor = (percentage: number): string => {
  if (percentage < 50) return 'bg-green-500';
  if (percentage < 75) return 'bg-yellow-500';
  return 'bg-red-500';
};
