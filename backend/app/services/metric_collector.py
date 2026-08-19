import psutil
import logging
from datetime import datetime
from typing import Dict, Any
from app.schemas.metric import MetricCreate

logger = logging.getLogger(__name__)


class MetricCollector:
    """Service for collecting system metrics."""
    
    @staticmethod
    def get_cpu_usage() -> float:
        """Get current CPU usage percentage."""
        try:
            return psutil.cpu_percent(interval=0.1)
        except Exception as e:
            logger.error(f"Error getting CPU usage: {e}")
            return 0.0
    
    @staticmethod
    def get_memory_usage() -> float:
        """Get current memory usage percentage."""
        try:
            memory = psutil.virtual_memory()
            return memory.percent
        except Exception as e:
            logger.error(f"Error getting memory usage: {e}")
            return 0.0
    
    @staticmethod
    def get_disk_usage() -> float:
        """Get current disk usage percentage."""
        try:
            disk = psutil.disk_usage('/')
            return (disk.used / disk.total) * 100
        except Exception as e:
            logger.error(f"Error getting disk usage: {e}")
            return 0.0
    
    @staticmethod
    def get_uptime() -> float:
        """Get system uptime in seconds."""
        try:
            return psutil.boot_time()
        except Exception as e:
            logger.error(f"Error getting uptime: {e}")
            return 0.0
    
    @staticmethod
    def get_process_count() -> int:
        """Get number of running processes."""
        try:
            return len(psutil.pids())
        except Exception as e:
            logger.error(f"Error getting process count: {e}")
            return 0
    
    @staticmethod
    def collect_metrics() -> Dict[str, Any]:
        """Collect all system metrics."""
        try:
            metrics = {
                "cpu_usage": MetricCollector.get_cpu_usage(),
                "memory_usage": MetricCollector.get_memory_usage(),
                "disk_usage": MetricCollector.get_disk_usage(),
                "uptime": MetricCollector.get_uptime(),
                "process_count": MetricCollector.get_process_count(),
                "timestamp": datetime.utcnow(),
            }
            logger.info(f"Collected metrics: {metrics}")
            return metrics
        except Exception as e:
            logger.error(f"Error collecting metrics: {e}")
            raise
    
    @staticmethod
    def create_metric_dto() -> MetricCreate:
        """Create a MetricCreate DTO with current metrics."""
        metrics = MetricCollector.collect_metrics()
        return MetricCreate(
            cpu_usage=metrics["cpu_usage"],
            memory_usage=metrics["memory_usage"],
            disk_usage=metrics["disk_usage"],
            uptime=metrics["uptime"],
            process_count=metrics["process_count"],
        )
