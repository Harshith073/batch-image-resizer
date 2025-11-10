# Contributing to Batch Image Resizer

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## Code of Conduct

Be respectful, professional, and constructive in all interactions.

## Getting Started

### Development Setup

```bash
# Fork and clone the repository
git clone https://github.com/YOUR-USERNAME/batch-image-resizer.git
cd batch-image-resizer

# Set up development environment
./scripts/setup_dev.sh

# Or manually
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev,gui]"
pre-commit install
```

### Making Changes

1. Create a feature branch
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes following our coding standards

3. Run tests and linters
   ```bash
   make test
   make lint
   ```

4. Commit with clear messages
   ```bash
   git commit -m "feat: add amazing feature"
   ```

5. Push and create a Pull Request
   ```bash
   git push origin feature/your-feature-name
   ```

## Coding Standards

- **Python Version**: 3.9+
- **Style**: Black, isort, Ruff
- **Type Hints**: Required for all code
- **Docstrings**: Required for public APIs
- **Tests**: Required for new features

## Pull Request Process

1. Update documentation
2. Add tests for new features
3. Ensure all CI checks pass
4. Request review from maintainers
5. Address review feedback
6. Squash commits if requested

## Questions?

Open an issue or discussion on GitHub.
