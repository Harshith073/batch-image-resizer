.PHONY: help install dev test lint format clean build docker run-cli run-gui

# Colors for output
BLUE := \033[0;34m
GREEN := \033[0;32m
RED := \033[0;31m
NC := \033[0m # No Color

help: ## Show this help message
	@echo '$(BLUE)Batch Image Resizer - Makefile Commands$(NC)'
	@echo ''
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "$(GREEN)%-20s$(NC) %s\n", $$1, $$2}'

install: ## Install package in production mode
	pip install -e .

dev: ## Install package in development mode with all dependencies
	pip install -e ".[dev,gui,performance]"
	pre-commit install

test: ## Run tests with coverage
	pytest -v --cov --cov-report=html --cov-report=term

test-fast: ## Run tests without coverage
	pytest -v -x

lint: ## Run all linters
	ruff check src/ tests/
	black --check src/ tests/
	isort --check-only src/ tests/
	mypy src/

format: ## Format code with black, isort, and ruff
	black src/ tests/
	isort src/ tests/
	ruff check --fix src/ tests/

security: ## Run security checks
	bandit -r src/
	safety check

type-check: ## Run type checking
	mypy src/

clean: ## Clean build artifacts and cache
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name '*.pyc' -delete
	find . -type f -name '*.pyo' -delete
	find . -type d -name '*.egg-info' -exec rm -rf {} + 2>/dev/null || true
	rm -rf build/ dist/ .eggs/ htmlcov/ .coverage coverage.xml .pytest_cache/ .mypy_cache/ .ruff_cache/

build: clean ## Build distribution packages
	python -m build

docker-build: ## Build Docker image
	docker build -t batch-image-resizer:latest .

docker-build-dev: ## Build development Docker image
	docker build -f Dockerfile.dev -t batch-image-resizer:dev .

docker-run: ## Run Docker container
	docker-compose up batch-resizer-cli

docker-dev: ## Run development Docker container
	docker-compose run --rm batch-resizer-dev

run-cli: ## Run CLI application
	batch-resize --help

run-gui: ## Run GUI application
	batch-resize-gui

benchmark: ## Run performance benchmarks
	@echo "$(BLUE)Running performance benchmarks...$(NC)"
	python scripts/benchmark.py

pre-commit: ## Run pre-commit hooks on all files
	pre-commit run --all-files

release: ## Create a new release (requires VERSION variable)
	@if [ -z "$(VERSION)" ]; then \
		echo "$(RED)ERROR: VERSION not set. Use: make release VERSION=1.0.0$(NC)"; \
		exit 1; \
	fi
	git tag -a v$(VERSION) -m "Release v$(VERSION)"
	git push origin v$(VERSION)

ci: lint test security ## Run all CI checks locally

.DEFAULT_GOAL := help
