import logging
import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.db.session import init_db
from app.api import metrics_router
from app.services.metric_collector import MetricCollector
from app.services.metric_service import MetricService
from app.db.session import SessionLocal

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


# Background task for metric collection
async def collect_metrics_periodically():
    """Background task to collect metrics periodically."""
    while True:
        try:
            db = SessionLocal()
            try:
                metric_dto = MetricCollector.create_metric_dto()
                MetricService.create_metric(db, metric_dto)
                logger.info("Successfully collected and stored metrics")
            except Exception as e:
                logger.error(f"Error collecting metrics: {e}")
            finally:
                db.close()
        except Exception as e:
            logger.error(f"Error in metric collection loop: {e}")
        
        await asyncio.sleep(settings.COLLECTION_INTERVAL)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager."""
    # Startup
    logger.info("Starting up application...")
    init_db()
    logger.info("Database initialized")
    
    # Start background metric collection
    asyncio.create_task(collect_metrics_periodically())
    logger.info("Started metric collection background task")
    
    yield
    
    # Shutdown
    logger.info("Shutting down application...")


# Create FastAPI application
app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    description="System Monitoring Dashboard API",
    lifespan=lifespan,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(metrics_router, prefix=settings.API_V1_STR)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "System Monitoring Dashboard API",
        "version": "1.0.0",
        "docs": "/docs",
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    health_data = MetricService.get_health_status()
    return health_data
