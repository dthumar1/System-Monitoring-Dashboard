from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class MetricBase(BaseModel):
    """Base schema for metric data."""
    cpu_usage: float = Field(..., ge=0, le=100, description="CPU usage percentage")
    memory_usage: float = Field(..., ge=0, le=100, description="Memory usage percentage")
    disk_usage: float = Field(..., ge=0, le=100, description="Disk usage percentage")
    uptime: float = Field(..., ge=0, description="System uptime in seconds")
    process_count: int = Field(..., ge=0, description="Number of running processes")


class MetricCreate(MetricBase):
    """Schema for creating a metric."""
    pass


class MetricResponse(MetricBase):
    """Schema for metric response."""
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True


class HealthResponse(BaseModel):
    """Schema for health check response."""
    status: str
    timestamp: datetime
    database_connected: bool


class CurrentMetricsResponse(BaseModel):
    """Schema for current metrics response."""
    cpu_usage: float
    memory_usage: float
    disk_usage: float
    uptime: float
    process_count: int
    timestamp: datetime


class HistoryMetricsResponse(BaseModel):
    """Schema for historical metrics response."""
    metrics: list[MetricResponse]
    total_count: int
