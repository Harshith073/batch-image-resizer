#!/bin/bash
# Development environment setup script

set -e

echo "========================================="
echo "Batch Image Resizer - Dev Setup"
echo "========================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

required_version="3.9"
if [ "$(printf '%s\n' "$required_version" "$python_version" | sort -V | head -n1)" != "$required_version" ]; then
    echo "ERROR: Python 3.9+ required"
    exit 1
fi

# Create virtual environment
echo ""
echo "Creating virtual environment..."
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
    echo "Virtual environment created"
else
    echo "Virtual environment already exists"
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip setuptools wheel

# Install package with dev dependencies
echo ""
echo "Installing package with development dependencies..."
pip install -e ".[dev,gui]"

# Install pre-commit hooks
echo ""
echo "Installing pre-commit hooks..."
pre-commit install
pre-commit install --hook-type commit-msg

# Run initial checks
echo ""
echo "Running initial checks..."
echo "  - Linting..."
ruff check src/ tests/ || true
echo "  - Type checking..."
mypy src/ || true
echo "  - Tests..."
pytest -v --tb=short || true

echo ""
echo "========================================="
echo "Setup complete!"
echo "========================================="
echo ""
echo "Next steps:"
echo "  1. Activate environment: source .venv/bin/activate"
echo "  2. Run tests: make test"
echo "  3. Format code: make format"
echo "  4. Run CLI: batch-resize --help"
echo "  5. Run GUI: batch-resize-gui"
echo ""
