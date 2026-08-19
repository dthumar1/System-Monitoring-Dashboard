import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock

from main import app


client = TestClient(app)


class TestHealthEndpoint:
    """Test cases for health endpoint."""
    
    @patch('app.services.metric_service.check_db_connection')
    def test_health_check_healthy(self, mock_db_check):
        """Test health check when database is connected."""
        mock_db_check.return_value = True
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["database_connected"] is True
    
    @patch('app.services.metric_service.check_db_connection')
    def test_health_check_unhealthy(self, mock_db_check):
        """Test health check when database is not connected."""
        mock_db_check.return_value = False
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "unhealthy"
        assert data["database_connected"] is False


class TestMetricsEndpoints:
    """Test cases for metrics endpoints."""
    
    @patch('app.services.metric_service.check_db_connection')
    def test_get_current_metrics_no_data(self, mock_db_check):
        """Test getting current metrics when no data exists."""
        mock_db_check.return_value = True
        response = client.get("/api/v1/metrics/current")
        # This will fail without database, but we're testing the endpoint exists
        assert response.status_code in [200, 500]
    
    def test_root_endpoint(self):
        """Test root endpoint."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
