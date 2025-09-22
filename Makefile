.PHONY: help install install-dev test lint format clean build upload

help:
	@echo "Available commands:"
	@echo "  install     Install the package and dependencies"
	@echo "  install-dev Install development dependencies"
	@echo "  test        Run tests with coverage"
	@echo "  lint        Run linting checks"
	@echo "  format      Format code with black"
	@echo "  clean       Clean build artifacts"
	@echo "  build       Build the package"
	@echo "  upload      Upload to PyPI (requires credentials)"

install:
	pip install -e .

install-dev:
	pip install -e ".[dev]"
	pip install -e ".[viz]"

test:
	pytest --cov=. --cov-report=html --cov-report=term-missing

lint:
	flake8 *.py
	mypy *.py

format:
	black *.py

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf htmlcov/
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build: clean
	python -m build

upload: build
	python -m twine upload dist/*

run:
	python Main.py

# Development shortcuts
dev-setup: install-dev
	@echo "Development environment ready!"

check: lint test
	@echo "All checks passed!"
