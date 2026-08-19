# System Monitoring Dashboard

A comprehensive real-time system monitoring platform that collects and displays system health metrics including CPU usage, memory usage, disk usage, system uptime, and process count.

## Architecture

The application follows a microservices architecture with clear separation of concerns:

```
┌─────────────────┐      ┌─────────────────┐      ┌─────────────────┐
│   Frontend      │      │    Backend      │      │   PostgreSQL    │
│  (React + TS)   │─────▶│   (FastAPI)     │─────▶│   Database      │
│   Port: 3000    │      │   Port: 8000    │      │   Port: 5432    │
└─────────────────┘      └─────────────────┘      └─────────────────┘
                                │
                                ▼
                        ┌─────────────────┐
                        │  Metric         │
                        │  Collector      │
                        │  (Background)   │
                        └─────────────────┘
```

### Backend Architecture

- **Models**: SQLAlchemy ORM models for database schema
- **Schemas**: Pydantic models for request/response validation
- **Services**: Business logic for metric collection and database operations
- **API Routes**: FastAPI endpoints with proper error handling
- **Core**: Configuration and application settings
- **Database**: PostgreSQL connection management with session handling

### Frontend Architecture

- **Components**: Reusable React components with TypeScript
- **Services**: API client with Axios for backend communication
- **Types**: TypeScript interfaces for type safety
- **Utils**: Helper functions for data formatting and display
- **Charts**: Recharts for historical data visualization

## Features

### Backend
- **Real-time Metric Collection**: Background task collecting system metrics every 5 seconds
- **RESTful API**: Comprehensive API endpoints for all operations
- **Database Persistence**: Historical metrics stored in PostgreSQL
- **Health Checks**: Application and database health monitoring
- **Error Handling**: Comprehensive logging and error management
- **Input Validation**: Pydantic schemas for request validation
- **Unit Tests**: Test coverage for critical components

### Frontend
- **Real-time Dashboard**: Auto-refreshing metrics every 5 seconds
- **Visual Charts**: Historical data visualization with line charts
- **Health Status**: Real-time application health monitoring
- **Responsive Design**: Mobile-friendly interface with Tailwind CSS
- **Error Handling**: Graceful error display and retry functionality
- **Type Safety**: Full TypeScript implementation

## Tech Stack

### Backend
- **Python 3.11**: Core programming language
- **FastAPI 0.104**: Modern web framework for building APIs
- **SQLAlchemy 2.0**: SQL toolkit and ORM
- **PostgreSQL 15**: Relational database
- **Pydantic 2.5**: Data validation using Python type annotations
- **psutil 5.9**: System and process utilities
- **Uvicorn**: ASGI server
- **Pytest**: Testing framework

### Frontend
- **React 18**: UI library
- **TypeScript**: Type-safe JavaScript
- **Vite 5**: Build tool and dev server
- **Tailwind CSS 3**: Utility-first CSS framework
- **Recharts 2.10**: Chart library for data visualization
- **Axios 1.6**: HTTP client

### DevOps
- **Docker**: Containerization
- **Docker Compose**: Multi-container orchestration
- **PostgreSQL 15 Alpine**: Lightweight database image

## Setup

### Prerequisites
- Docker and Docker Compose installed
- Node.js 18+ (for local frontend development)
- Python 3.11+ (for local backend development)

### Quick Start with Docker

1. **Clone the repository**
```bash
git clone https://github.com/dthumar1/System-Monitoring-Dashboard.git
cd System-Monitoring-Dashboard
```

2. **Start the application**
```bash
docker-compose up --build
```

3. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Database: localhost:5432

### Local Development Setup

#### Backend Setup

1. **Navigate to backend directory**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Start PostgreSQL** (using Docker or local installation)
```bash
docker run -d --name postgres \
  -e POSTGRES_USER=monitor \
  -e POSTGRES_PASSWORD=monitor \
  -e POSTGRES_DB=monitoring \
  -p 5432:5432 \
  postgres:15-alpine
```

6. **Run the application**
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend Setup

1. **Navigate to frontend directory**
```bash
cd frontend
```

2. **Install dependencies**
```bash
npm install
```

3. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your API URL
```

4. **Start the development server**
```bash
npm run dev
```

## Docker Instructions

### Build and Start All Services
```bash
docker-compose up --build
```

### Start Services (without rebuilding)
```bash
docker-compose up
```

### Stop Services
```bash
docker-compose down
```

### Stop Services and Remove Volumes
```bash
docker-compose down -v
```

### View Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f postgres
```

### Restart Specific Service
```bash
docker-compose restart backend
```

## API Documentation

### Base URL
```
http://localhost:8000
```

### Endpoints

#### Health Check
```http
GET /health
```
Returns application health status and database connection status.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T00:00:00",
  "database_connected": true
}
```

#### Current Metrics
```http
GET /api/v1/metrics/current
```
Returns the most recent system metrics.

**Response:**
```json
{
  "cpu_usage": 45.5,
  "memory_usage": 65.2,
  "disk_usage": 55.8,
  "uptime": 1234567.89,
  "process_count": 150,
  "timestamp": "2024-01-01T00:00:00"
}
```

#### Metrics History
```http
GET /api/v1/metrics/history?limit=100&hours=24
```
Returns historical metrics within a time range.

**Query Parameters:**
- `limit` (optional): Number of records to return (1-1000, default: 100)
- `hours` (optional): Hours of history to retrieve (1-168, default: 24)

**Response:**
```json
{
  "metrics": [
    {
      "id": 1,
      "timestamp": "2024-01-01T00:00:00",
      "cpu_usage": 45.5,
      "memory_usage": 65.2,
      "disk_usage": 55.8,
      "uptime": 1234567.89,
      "process_count": 150
    }
  ],
  "total_count": 100
}
```

#### CPU History
```http
GET /api/v1/metrics/cpu?limit=100&hours=24
```
Returns CPU usage history for charting.

**Response:**
```json
{
  "data": [
    {
      "timestamp": "2024-01-01T00:00:00",
      "value": 45.5
    }
  ]
}
```

#### Memory History
```http
GET /api/v1/metrics/memory?limit=100&hours=24
```
Returns memory usage history for charting.

**Response:**
```json
{
  "data": [
    {
      "timestamp": "2024-01-01T00:00:00",
      "value": 65.2
    }
  ]
}
```

#### Disk History
```http
GET /api/v1/metrics/disk?limit=100&hours=24
```
Returns disk usage history for charting.

**Response:**
```json
{
  "data": [
    {
      "timestamp": "2024-01-01T00:00:00",
      "value": 55.8
    }
  ]
}
```

### Interactive API Documentation
Visit http://localhost:8000/docs for interactive API documentation with Swagger UI.

## Testing Instructions

### Backend Tests

1. **Navigate to backend directory**
```bash
cd backend
```

2. **Install test dependencies**
```bash
pip install -r requirements.txt
```

3. **Run tests**
```bash
pytest
```

4. **Run tests with coverage**
```bash
pytest --cov=app --cov-report=html
```

### Test Coverage
- Metric collector tests
- API endpoint tests
- Database operation tests
- Health check tests

## Project Structure

```
System-Monitoring-Dashboard/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   └── metrics.py          # API route handlers
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   └── config.py           # Application configuration
│   │   ├── db/
│   │   │   ├── __init__.py
│   │   │   └── session.py          # Database session management
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   └── metric.py           # SQLAlchemy models
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   └── metric.py           # Pydantic schemas
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── metric_collector.py # System metric collection
│   │   │   └── metric_service.py   # Business logic
│   │   └── __init__.py
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── conftest.py             # Pytest configuration
│   │   ├── test_api.py             # API tests
│   │   └── test_metric_collector.py # Service tests
│   ├── main.py                     # FastAPI application entry point
│   ├── requirements.txt            # Python dependencies
│   ├── Dockerfile                  # Backend Docker configuration
│   └── .env.example                # Environment variables template
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── HealthStatus.tsx    # Health status component
│   │   │   ├── MetricCard.tsx      # Metric card component
│   │   │   ├── MetricChart.tsx     # Chart component
│   │   │   └── SystemInfo.tsx      # System info component
│   │   ├── services/
│   │   │   └── api.ts              # API client
│   │   ├── types/
│   │   │   └── index.ts            # TypeScript types
│   │   ├── utils/
│   │   │   └── formatting.ts       # Utility functions
│   │   ├── App.tsx                 # Main application component
│   │   ├── main.tsx                # Application entry point
│   │   ├── index.css               # Global styles
│   │   └── vite-env.d.ts           # Vite type definitions
│   ├── package.json                # Node dependencies
│   ├── tsconfig.json               # TypeScript configuration
│   ├── vite.config.ts              # Vite configuration
│   ├── tailwind.config.js          # Tailwind CSS configuration
│   ├── Dockerfile                  # Frontend Docker configuration
│   └── .env.example                # Environment variables template
├── docker-compose.yml              # Docker Compose configuration
└── README.md                       # This file
```

## Configuration

### Backend Environment Variables

- `DATABASE_URL`: PostgreSQL connection string
- `API_V1_STR`: API version prefix (default: /api/v1)
- `PROJECT_NAME`: Application name
- `COLLECTION_INTERVAL`: Metric collection interval in seconds (default: 5)
- `BACKEND_CORS_ORIGINS`: Allowed CORS origins

### Frontend Environment Variables

- `VITE_API_URL`: Backend API URL

## Monitoring Metrics

The system collects the following metrics:

- **CPU Usage**: Percentage of CPU utilization
- **Memory Usage**: Percentage of RAM utilization
- **Disk Usage**: Percentage of disk space utilization
- **System Uptime**: Time since system boot in seconds
- **Process Count**: Number of running processes
- **Timestamp**: Metric collection timestamp

## Troubleshooting

### Database Connection Issues
- Ensure PostgreSQL is running: `docker-compose ps postgres`
- Check database logs: `docker-compose logs postgres`
- Verify connection string in environment variables

### Frontend API Connection Issues
- Ensure backend is running: `docker-compose ps backend`
- Check API URL in frontend .env file
- Verify CORS configuration in backend

### Docker Build Issues
- Clear Docker cache: `docker system prune -a`
- Rebuild specific service: `docker-compose build backend`
- Check disk space: `docker system df`

## License

This project is licensed under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions, please open an issue on GitHub.

## Acknowledgments

- Built with FastAPI and React
- Charts powered by Recharts
- Styled with Tailwind CSS
