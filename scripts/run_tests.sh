#!/bin/bash

# Test runner script for Music Trend Analyzer

echo "Running Music Trend Analyzer Test Suite"
echo "========================================"

# Check if pytest is installed
if ! command -v pytest &> /dev/null; then
    echo "Error: pytest is not installed. Please install it with:"
    echo "pip install pytest pytest-cov"
    exit 1
fi

# Run tests with coverage
echo "Running tests with coverage..."
pytest tests/ --cov=. --cov-report=html --cov-report=term-missing --verbose

# Check test results
if [ $? -eq 0 ]; then
    echo ""
    echo "✅ All tests passed!"
    echo "📊 Coverage report generated in htmlcov/index.html"
else
    echo ""
    echo "❌ Some tests failed. Please check the output above."
    exit 1
fi

echo ""
echo "Test run completed."
