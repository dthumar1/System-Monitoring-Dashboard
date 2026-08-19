import pytest
from unittest.mock import patch, MagicMock
from app.services.metric_collector import MetricCollector
from app.schemas.metric import MetricCreate


class TestMetricCollector:
    """Test cases for MetricCollector."""
    
    @patch('app.services.metric_collector.psutil.cpu_percent')
    def test_get_cpu_usage(self, mock_cpu_percent):
        """Test CPU usage collection."""
        mock_cpu_percent.return_value = 45.5
        result = MetricCollector.get_cpu_usage()
        assert result == 45.5
        mock_cpu_percent.assert_called_once()
    
    @patch('app.services.metric_collector.psutil.virtual_memory')
    def test_get_memory_usage(self, mock_virtual_memory):
        """Test memory usage collection."""
        mock_memory = MagicMock()
        mock_memory.percent = 65.2
        mock_virtual_memory.return_value = mock_memory
        result = MetricCollector.get_memory_usage()
        assert result == 65.2
        mock_virtual_memory.assert_called_once()
    
    @patch('app.services.metric_collector.psutil.disk_usage')
    def test_get_disk_usage(self, mock_disk_usage):
        """Test disk usage collection."""
        mock_disk = MagicMock()
        mock_disk.used = 500 * 1024 * 1024 * 1024  # 500 GB
        mock_disk.total = 1000 * 1024 * 1024 * 1024  # 1000 GB
        mock_disk_usage.return_value = mock_disk
        result = MetricCollector.get_disk_usage()
        assert result == 50.0
        mock_disk_usage.assert_called_once()
    
    @patch('app.services.metric_collector.psutil.boot_time')
    def test_get_uptime(self, mock_boot_time):
        """Test uptime collection."""
        mock_boot_time.return_value = 1234567890.0
        result = MetricCollector.get_uptime()
        assert result == 1234567890.0
        mock_boot_time.assert_called_once()
    
    @patch('app.services.metric_collector.psutil.pids')
    def test_get_process_count(self, mock_pids):
        """Test process count collection."""
        mock_pids.return_value = [1, 2, 3, 4, 5]
        result = MetricCollector.get_process_count()
        assert result == 5
        mock_pids.assert_called_once()
    
    @patch.object(MetricCollector, 'get_cpu_usage')
    @patch.object(MetricCollector, 'get_memory_usage')
    @patch.object(MetricCollector, 'get_disk_usage')
    @patch.object(MetricCollector, 'get_uptime')
    @patch.object(MetricCollector, 'get_process_count')
    def test_collect_metrics(self, mock_processes, mock_uptime, mock_disk, 
                             mock_memory, mock_cpu):
        """Test collecting all metrics."""
        mock_cpu.return_value = 30.0
        mock_memory.return_value = 50.0
        mock_disk.return_value = 60.0
        mock_uptime.return_value = 1000.0
        mock_processes.return_value = 10
        
        result = MetricCollector.collect_metrics()
        
        assert result["cpu_usage"] == 30.0
        assert result["memory_usage"] == 50.0
        assert result["disk_usage"] == 60.0
        assert result["uptime"] == 1000.0
        assert result["process_count"] == 10
        assert "timestamp" in result
    
    @patch.object(MetricCollector, 'collect_metrics')
    def test_create_metric_dto(self, mock_collect):
        """Test creating MetricCreate DTO."""
        mock_collect.return_value = {
            "cpu_usage": 25.0,
            "memory_usage": 45.0,
            "disk_usage": 55.0,
            "uptime": 2000.0,
            "process_count": 15,
            "timestamp": None,
        }
        
        result = MetricCollector.create_metric_dto()
        
        assert isinstance(result, MetricCreate)
        assert result.cpu_usage == 25.0
        assert result.memory_usage == 45.0
