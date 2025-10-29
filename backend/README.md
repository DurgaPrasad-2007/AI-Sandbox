# AI Sandbox Backend

A modern, scalable backend for AI simulation and reality engine applications. Built with FastAPI, SQLAlchemy, and following 2025 Python best practices.

## Features

- **FastAPI**: High-performance async API framework
- **Poetry**: Modern dependency management and packaging
- **SQLAlchemy 2.0**: Async ORM with type hints
- **Pydantic v2**: Data validation and serialization
- **Structured Logging**: JSON logging with structlog
- **Type Hints**: Full type safety throughout
- **Modern Python**: Python 3.11+ with latest features

## Project Structure

```
backend/
├── src/
│   └── ai_sandbox/
│       ├── __init__.py
│       ├── main.py                 # FastAPI application
│       ├── api/                    # API routes and endpoints
│       │   └── v1/
│       │       ├── api.py
│       │       └── endpoints/
│       ├── core/                   # Core application components
│       │   ├── config.py          # Configuration management
│       │   ├── database.py        # Database setup
│       │   ├── exceptions.py      # Custom exceptions
│       │   └── logging.py         # Logging configuration
│       ├── models/                 # SQLAlchemy database models
│       │   ├── simulation.py
│       │   └── world_state.py
│       ├── schemas/                # Pydantic schemas
│       │   ├── base.py
│       │   ├── simulation.py
│       │   └── world_state.py
│       ├── services/               # Business logic services
│       │   ├── base.py
│       │   ├── simulation.py
│       │   └── world_state.py
│       └── utils/                  # Utility functions
│           └── helpers.py
├── tests/                          # Test suite
├── pyproject.toml                  # Poetry configuration
├── env.example                     # Environment variables template
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.11+
- Poetry
- PostgreSQL
- Redis (optional)

### Installation

1. **Install Poetry** (if not already installed):
   ```bash
   curl -sSL https://install.python-poetry.org | python3 -
   ```

2. **Clone and navigate to the backend directory**:
   ```bash
   cd backend
   ```

3. **Install dependencies**:
   ```bash
   poetry install
   ```

4. **Set up environment variables**:
   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

5. **Activate the virtual environment**:
   ```bash
   poetry shell
   ```

### Running the Application

1. **Start the development server**:
   ```bash
   poetry run uvicorn ai_sandbox.main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Access the API**:
   - API: http://localhost:8000
   - Interactive docs: http://localhost:8000/docs
   - Health check: http://localhost:8000/api/v1/health

### Database Setup

1. **Create a PostgreSQL database**:
   ```sql
   CREATE DATABASE ai_sandbox;
   ```

2. **Update the DATABASE_URL in your .env file**:
   ```
   DATABASE_URL=postgresql+asyncpg://username:password@localhost:5432/ai_sandbox
   ```

3. **Run database migrations** (when available):
   ```bash
   poetry run alembic upgrade head
   ```

## Development

### Code Quality

The project uses several tools to maintain code quality:

- **Black**: Code formatting
- **isort**: Import sorting
- **flake8**: Linting
- **mypy**: Type checking
- **pytest**: Testing

Run all quality checks:
```bash
poetry run black src/
poetry run isort src/
poetry run flake8 src/
poetry run mypy src/
poetry run pytest
```

### Adding Dependencies

Add new dependencies using Poetry:
```bash
# Runtime dependency
poetry add package-name

# Development dependency
poetry add --group dev package-name

# Test dependency
poetry add --group test package-name
```

### Project Standards

This project follows 2025 Python best practices:

1. **Type Hints**: All functions and methods have type hints
2. **Async/Await**: Uses async patterns throughout
3. **Pydantic v2**: Modern data validation
4. **SQLAlchemy 2.0**: Async ORM with proper typing
5. **Structured Logging**: JSON logging for production
6. **Error Handling**: Custom exceptions with proper HTTP status codes
7. **Configuration**: Environment-based configuration with validation
8. **Testing**: Comprehensive test coverage
9. **Documentation**: Docstrings and type hints for all public APIs

## API Endpoints

### Health Check
- `GET /api/v1/health/` - Basic health check
- `GET /api/v1/health/ready` - Readiness check with database
- `GET /api/v1/health/live` - Liveness check

### Simulations
- `POST /api/v1/simulation/` - Create simulation
- `GET /api/v1/simulation/` - List simulations
- `GET /api/v1/simulation/{id}` - Get simulation
- `PUT /api/v1/simulation/{id}` - Update simulation
- `DELETE /api/v1/simulation/{id}` - Delete simulation

### World State
- `GET /api/v1/world-state/` - Get current world state
- `PUT /api/v1/world-state/` - Update world state
- `GET /api/v1/world-state/history` - Get world state history
- `POST /api/v1/world-state/reset` - Reset world state

## Contributing

1. Follow the existing code style and patterns
2. Add type hints to all new code
3. Write tests for new functionality
4. Update documentation as needed
5. Run quality checks before committing

## License

This project is licensed under the MIT License.
