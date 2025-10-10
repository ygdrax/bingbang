.PHONY: help install install-dev test test-cov lint format type-check security check clean pre-commit build

# Default target
help: ## Show this help message
	@echo "Available commands:"
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  \033[36m%-15s\033[0m %s\n", $$1, $$2}' $(MAKEFILE_LIST)

install: ## Install the package
	uv pip install -e .

install-dev: ## Install the package with development dependencies
	uv pip install -e ".[dev]"

test: ## Run tests
	@echo "Running tests..."
	python -m pytest

test-cov: ## Run tests with coverage
	python -m pytest --cov=bingbang --cov-report=term-missing --cov-report=html

lint: ## Run linting (ruff check)
	ruff check .

format: ## Format code (ruff format)
	ruff format .

format-check: ## Check code formatting (ruff format --check)
	ruff format --check .

type-check: ## Run type checking (mypy)
	mypy bingbang

security: ## Run security checks (bandit)
	bandit -r bingbang

check: lint format-check type-check security ## Run all checks (lint, format-check, type-check, security)
	@echo "All checks completed!"

clean: ## Clean cache and build artifacts
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf .coverage
	rm -rf htmlcov/
	rm -rf .mypy_cache/
	rm -rf .ruff_cache/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build: ## Build the package
	uv build

demo: ## Run a demo of bingbang
	@echo "Running bingbang demo..."
	@echo "Creating a test project in /tmp/demo-project"
	rm -rf /tmp/demo-project
	python -m bingbang.cli init demo-project \
		--author "Demo Author" \
		--email "demo@example.com" \
		--description "A demo project created by bingbang" \
		--github "demouser" \
		--python "3.9" \
		--force
	@echo "Demo project created! Check /tmp/demo-project"

# Development workflow
dev-setup: install-dev ## Complete development setup
	@echo "Development environment setup complete!"

dev-test: clean test ## Run tests in clean environment
	@echo "Development tests completed!"

# Quick commands
quick-test: ## Run tests without coverage
	python -m pytest -x

quick-check: lint type-check ## Run quick checks (lint + type-check)
	@echo "Quick checks completed!"