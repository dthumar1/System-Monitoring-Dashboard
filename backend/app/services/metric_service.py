from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional
from datetime import datetime, timedelta
import logging

from app.models.metric import Metric
from app.schemas.metric import MetricCreate, MetricResponse
from app.db.session import check_db_connection

logger = logging.getLogger(__name__)


class MetricService:
    """Service for managing metrics in the database."""
    
    @staticmethod
    def create_metric(db: Session, metric: MetricCreate) -> Metric:
        """Create a new metric record."""
        try:
            db_metric = Metric(
                cpu_usage=metric.cpu_usage,
                memory_usage=metric.memory_usage,
                disk_usage=metric.disk_usage,
                uptime=metric.uptime,
                process_count=metric.process_count,
                timestamp=datetime.utcnow(),
            )
            db.add(db_metric)
            db.commit()
            db.refresh(db_metric)
            logger.info(f"Created metric with id: {db_metric.id}")
            return db_metric
        except Exception as e:
            logger.error(f"Error creating metric: {e}")
            db.rollback()
            raise
    
    @staticmethod
    def get_current_metric(db: Session) -> Optional[Metric]:
        """Get the most recent metric."""
        try:
            return db.query(Metric).order_by(desc(Metric.timestamp)).first()
        except Exception as e:
            logger.error(f"Error getting current metric: {e}")
            raise
    
    @staticmethod
    def get_metrics_history(
        db: Session, 
        limit: int = 100, 
        hours: int = 24
    ) -> List[Metric]:
        """Get historical metrics within a time range."""
        try:
            time_threshold = datetime.utcnow() - timedelta(hours=hours)
            return db.query(Metric)\
                .filter(Metric.timestamp >= time_threshold)\
                .order_by(desc(Metric.timestamp))\
                .limit(limit)\
                .all()
        except Exception as e:
            logger.error(f"Error getting metrics history: {e}")
            raise
    
    @staticmethod
    def get_cpu_history(
        db: Session, 
        limit: int = 100, 
        hours: int = 24
    ) -> List[dict]:
        """Get CPU usage history."""
        try:
            time_threshold = datetime.utcnow() - timedelta(hours=hours)
            metrics = db.query(Metric)\
                .filter(Metric.timestamp >= time_threshold)\
                .order_by(desc(Metric.timestamp))\
                .limit(limit)\
                .all()
            return [
                {"timestamp": m.timestamp.isoformat(), "value": m.cpu_usage}
                for m in metrics
            ]
        except Exception as e:
            logger.error(f"Error getting CPU history: {e}")
            raise
    
    @staticmethod
    def get_memory_history(
        db: Session, 
        limit: int = 100, 
        hours: int = 24
    ) -> List[dict]:
        """Get memory usage history."""
        try:
            time_threshold = datetime.utcnow() - timedelta(hours=hours)
            metrics = db.query(Metric)\
                .filter(Metric.timestamp >= time_threshold)\
                .order_by(desc(Metric.timestamp))\
                .limit(limit)\
                .all()
            return [
                {"timestamp": m.timestamp.isoformat(), "value": m.memory_usage}
                for m in metrics
            ]
        except Exception as e:
            logger.error(f"Error getting memory history: {e}")
            raise
    
    @staticmethod
    def get_disk_history(
        db: Session, 
        limit: int = 100, 
        hours: int = 24
    ) -> List[dict]:
        """Get disk usage history."""
        try:
            time_threshold = datetime.utcnow() - timedelta(hours=hours)
            metrics = db.query(Metric)\
                .filter(Metric.timestamp >= time_threshold)\
                .order_by(desc(Metric.timestamp))\
                .limit(limit)\
                .all()
            return [
                {"timestamp": m.timestamp.isoformat(), "value": m.disk_usage}
                for m in metrics
            ]
        except Exception as e:
            logger.error(f"Error getting disk history: {e}")
            raise
    
    @staticmethod
    def get_health_status() -> dict:
        """Get application health status."""
        try:
            db_connected = check_db_connection()
            return {
                "status": "healthy" if db_connected else "unhealthy",
                "timestamp": datetime.utcnow().isoformat(),
                "database_connected": db_connected,
            }
        except Exception as e:
            logger.error(f"Error getting health status: {e}")
            return {
                "status": "unhealthy",
                "timestamp": datetime.utcnow().isoformat(),
                "database_connected": False,
            }
