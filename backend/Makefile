.PHONY: help install dev test lint format clean run docker-build docker-up docker-down

help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}'

install: ## Install dependencies
	poetry install

dev: ## Install development dependencies
	poetry install --with dev,test

test: ## Run tests
	poetry run pytest

test-cov: ## Run tests with coverage
	poetry run pytest --cov=ai_sandbox --cov-report=html --cov-report=term-missing

lint: ## Run linting
	poetry run flake8 src/
	poetry run mypy src/

format: ## Format code
	poetry run black src/
	poetry run isort src/

format-check: ## Check code formatting
	poetry run black --check src/
	poetry run isort --check-only src/

clean: ## Clean up temporary files
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .coverage htmlcov/ .pytest_cache/ .mypy_cache/

run: ## Run development server
	poetry run python run.py

run-prod: ## Run production server
	poetry run uvicorn ai_sandbox.main:app --host 0.0.0.0 --port 8000

docker-build: ## Build Docker image
	docker build -t ai-sandbox-backend .

docker-up: ## Start services with Docker Compose
	docker-compose up -d

docker-down: ## Stop Docker Compose services
	docker-compose down

docker-logs: ## View Docker Compose logs
	docker-compose logs -f

db-migrate: ## Run database migrations
	poetry run alembic upgrade head

db-revision: ## Create new database migration
	poetry run alembic revision --autogenerate -m "$(msg)"

check: format-check lint test ## Run all checks

ci: ## Run CI pipeline
	poetry install --with dev,test
	poetry run black --check src/
	poetry run isort --check-only src/
	poetry run flake8 src/
	poetry run mypy src/
	poetry run pytest --cov=ai_sandbox
