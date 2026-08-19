from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
import logging

from app.db.session import get_db
from app.schemas.metric import (
    MetricResponse,
    HealthResponse,
    CurrentMetricsResponse,
    HistoryMetricsResponse,
)
from app.services.metric_service import MetricService
from app.services.metric_collector import MetricCollector

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def get_health():
    """Health check endpoint."""
    try:
        health_data = MetricService.get_health_status()
        return HealthResponse(**health_data)
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(status_code=500, detail="Health check failed")


@router.get("/metrics/current", response_model=CurrentMetricsResponse)
async def get_current_metrics(db: Session = Depends(get_db)):
    """Get current system metrics."""
    try:
        metric = MetricService.get_current_metric(db)
        if not metric:
            # If no metrics exist, collect current metrics
            metric_dto = MetricCollector.create_metric_dto()
            metric = MetricService.create_metric(db, metric_dto)
        
        return CurrentMetricsResponse(
            cpu_usage=metric.cpu_usage,
            memory_usage=metric.memory_usage,
            disk_usage=metric.disk_usage,
            uptime=metric.uptime,
            process_count=metric.process_count,
            timestamp=metric.timestamp,
        )
    except Exception as e:
        logger.error(f"Error getting current metrics: {e}")
        raise HTTPException(status_code=500, detail="Failed to get current metrics")


@router.get("/metrics/history", response_model=HistoryMetricsResponse)
async def get_metrics_history(
    limit: int = Query(100, ge=1, le=1000, description="Number of records to return"),
    hours: int = Query(24, ge=1, le=168, description="Hours of history to retrieve"),
    db: Session = Depends(get_db),
):
    """Get historical metrics."""
    try:
        metrics = MetricService.get_metrics_history(db, limit=limit, hours=hours)
        return HistoryMetricsResponse(
            metrics=[MetricResponse.model_validate(m) for m in metrics],
            total_count=len(metrics),
        )
    except Exception as e:
        logger.error(f"Error getting metrics history: {e}")
        raise HTTPException(status_code=500, detail="Failed to get metrics history")


@router.get("/metrics/cpu")
async def get_cpu_history(
    limit: int = Query(100, ge=1, le=1000, description="Number of records to return"),
    hours: int = Query(24, ge=1, le=168, description="Hours of history to retrieve"),
    db: Session = Depends(get_db),
):
    """Get CPU usage history."""
    try:
        history = MetricService.get_cpu_history(db, limit=limit, hours=hours)
        return {"data": history}
    except Exception as e:
        logger.error(f"Error getting CPU history: {e}")
        raise HTTPException(status_code=500, detail="Failed to get CPU history")


@router.get("/metrics/memory")
async def get_memory_history(
    limit: int = Query(100, ge=1, le=1000, description="Number of records to return"),
    hours: int = Query(24, ge=1, le=168, description="Hours of history to retrieve"),
    db: Session = Depends(get_db),
):
    """Get memory usage history."""
    try:
        history = MetricService.get_memory_history(db, limit=limit, hours=hours)
        return {"data": history}
    except Exception as e:
        logger.error(f"Error getting memory history: {e}")
        raise HTTPException(status_code=500, detail="Failed to get memory history")


@router.get("/metrics/disk")
async def get_disk_history(
    limit: int = Query(100, ge=1, le=1000, description="Number of records to return"),
    hours: int = Query(24, ge=1, le=168, description="Hours of history to retrieve"),
    db: Session = Depends(get_db),
):
    """Get disk usage history."""
    try:
        history = MetricService.get_disk_history(db, limit=limit, hours=hours)
        return {"data": history}
    except Exception as e:
        logger.error(f"Error getting disk history: {e}")
        raise HTTPException(status_code=500, detail="Failed to get disk history")
