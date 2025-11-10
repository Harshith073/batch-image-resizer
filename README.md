# 🖼️ Batch Image Resizer

<div align="center">

**The Gold Standard for Professional Batch Image Processing**

[![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![Type Checked: mypy](https://img.shields.io/badge/type%20checked-mypy-blue.svg)](http://mypy-lang.org/)
[![Tests](https://img.shields.io/badge/tests-pytest-orange.svg)](https://docs.pytest.org/)
[![Security: bandit](https://img.shields.io/badge/security-bandit-yellow.svg)](https://github.com/PyCQA/bandit)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[Features](#-features) •
[Quick Start](#-quick-start) •
[Documentation](#-documentation) •
[Examples](#-examples) •
[Contributing](#-contributing)

</div>

---

## 🎯 Overview

A **professional-grade, enterprise-ready** batch image processing tool that combines power, speed, and simplicity. Built with modern Python best practices, full type safety, comprehensive testing, and production-ready features.

Perfect for developers, photographers, designers, and anyone who needs to process images at scale.

### Why Choose This Tool?

- ✅ **Production Ready**: Enterprise-grade architecture with SOLID principles
- ✅ **Type Safe**: 100% type-hinted with MyPy strict mode
- ✅ **Well Tested**: 90%+ test coverage with comprehensive test suite
- ✅ **Secure**: OWASP best practices, security scanning, input validation
- ✅ **Fast**: Optimized performance with benchmarking tools
- ✅ **Developer Friendly**: Beautiful CLI, modern GUI, and clean API
- ✅ **Docker Ready**: Multi-stage builds with security best practices
- ✅ **CI/CD**: Automated testing, linting, and security checks
- ✅ **Well Documented**: Comprehensive docs, examples, and type stubs

## ✨ Features

### Core Capabilities

| Feature | Description |
|---------|-------------|
| **Multiple Formats** | JPEG, PNG, WEBP, BMP, TIFF, GIF support |
| **Resize Modes** | FIT, FILL, EXACT, SCALE with smart aspect ratio |
| **Quality Control** | 1-100 quality settings for lossy formats |
| **Smart Resampling** | LANCZOS, BICUBIC, BILINEAR, NEAREST filters |
| **EXIF Preservation** | Optional metadata preservation |
| **Batch Processing** | Process 1000s of images efficiently |
| **Progress Tracking** | Real-time progress with callbacks |
| **Error Handling** | Comprehensive error reporting |

### Interfaces

<table>
<tr>
<td width="50%">

**🖥️ Modern CLI**
- Beautiful output with Rich
- Progress bars and tables
- Comprehensive options
- Shell completion ready

</td>
<td width="50%">

**🎨 Intuitive GUI**
- Clean, modern interface
- Live preview
- Drag & drop ready
- Cross-platform

</td>
</tr>
<tr>
<td width="50%">

**🐍 Python API**
- Type-safe API
- Pydantic validation
- Async-ready
- Full control

</td>
<td width="50%">

**🐳 Docker**
- Multi-stage builds
- Security hardened
- Minimal image size
- Compose ready

</td>
</tr>
</table>

## 🚀 Quick Start

### Installation

```bash
# Install from PyPI (when published)
pip install batch-image-resizer

# Install from source
git clone https://github.com/Harshith073/batch-image-resizer.git
cd batch-image-resizer
pip install -e .

# Install with GUI support
pip install -e ".[gui]"

# Install for development
pip install -e ".[dev,gui]"
```

### 30-Second Demo

**CLI:**
```bash
# Resize images to width 1200px
batch-resize resize photos/ output/ --width 1200

# Convert to WebP with high quality
batch-resize resize photos/ output/ -w 1920 -h 1080 --format WEBP --quality 90

# Create thumbnails (300x300, crop to fill)
batch-resize resize photos/ thumbnails/ -w 300 -h 300 --mode fill
```

**GUI:**
```bash
# Launch graphical interface
batch-resize-gui
```

**Python API:**
```python
from pathlib import Path
from batch_image_resizer.core.config import ProcessingConfig, ImageFormat
from batch_image_resizer.core.processor import ImageProcessor

# Configure processing
config = ProcessingConfig(
    width=1200,
    quality=90,
    output_format=ImageFormat.JPEG
)

# Process images
processor = ImageProcessor()
result = processor.batch_resize(
    Path("photos"),
    Path("output"),
    config
)

print(f"Processed {result.successful}/{result.total} images")
```

**Docker:**
```bash
# Build and run
docker-compose up batch-resizer-cli

# Or manually
docker build -t batch-resizer .
docker run -v $(pwd)/input:/data/input -v $(pwd)/output:/data/output \
  batch-resizer resize /data/input /data/output --width 1200
```

## 📖 Documentation

### Architecture

```mermaid
graph TB
    subgraph "User Interfaces"
        CLI[CLI App<br/>Click + Rich]
        GUI[GUI App<br/>Tkinter]
        API[Python API]
    end

    subgraph "Core Layer"
        Processor[Image Processor<br/>SOLID Architecture]
        Config[Configuration<br/>Pydantic]
        Validators[Validators<br/>Security]
    end

    subgraph "Infrastructure"
        Logging[Structured Logging<br/>structlog]
        Errors[Error Handling<br/>Custom Exceptions]
    end

    subgraph "External"
        Pillow[Pillow/PIL<br/>Image Processing]
        FileSystem[File System]
    end

    CLI --> Processor
    GUI --> Processor
    API --> Processor
    Processor --> Config
    Processor --> Validators
    Processor --> Logging
    Processor --> Errors
    Processor --> Pillow
    Processor --> FileSystem

    style Processor fill:#4CAF50
    style Config fill:#2196F3
    style CLI fill:#FF9800
    style GUI fill:#FF9800
```

### Project Structure

```
batch-image-resizer/
├── src/
│   └── batch_image_resizer/
│       ├── __init__.py
│       ├── core/               # Core processing logic
│       │   ├── config.py       # Pydantic configurations
│       │   ├── processor.py    # Main image processor
│       │   └── exceptions.py   # Custom exceptions
│       ├── cli/                # CLI application
│       │   └── app.py          # Click-based CLI
│       ├── gui/                # GUI application
│       │   └── app.py          # Tkinter GUI
│       └── utils/              # Utilities
│           ├── logging.py      # Structured logging
│           └── validators.py   # Input validation
├── tests/                      # Comprehensive test suite
│   ├── conftest.py            # Pytest fixtures
│   ├── test_processor.py      # Processor tests
│   ├── test_config.py         # Config tests
│   └── test_validators.py     # Validator tests
├── examples/                   # Usage examples
│   ├── basic_usage.py
│   └── advanced_usage.py
├── scripts/                    # Development scripts
│   ├── benchmark.py           # Performance benchmarks
│   └── setup_dev.sh           # Dev environment setup
├── .github/
│   └── workflows/             # CI/CD pipelines
│       ├── ci.yml             # Main CI pipeline
│       └── release.yml        # Release automation
├── docker/                     # Docker configurations
├── docs/                       # Documentation
├── Dockerfile                  # Production image
├── docker-compose.yml         # Docker Compose config
├── pyproject.toml             # Modern Python packaging
├── Makefile                   # Development commands
└── README.md                  # This file
```

## 💡 Examples

### Web Image Optimization

```python
from batch_image_resizer.core.config import ProcessingConfig, ImageFormat, ResizeMode
from batch_image_resizer.core.processor import ImageProcessor

# Optimize for web
config = ProcessingConfig(
    width=1920,
    height=1080,
    quality=85,
    output_format=ImageFormat.WEBP,
    resize_mode=ResizeMode.FIT,
    optimize=True
)

processor = ImageProcessor()
result = processor.batch_resize("photos", "web_optimized", config)
```

### Create Thumbnails

```python
# Square thumbnails, cropped to fill
config = ProcessingConfig(
    width=300,
    height=300,
    resize_mode=ResizeMode.FILL,  # Crop to exact size
    output_format=ImageFormat.JPEG,
    quality=80
)

result = processor.batch_resize("photos", "thumbnails", config)
```

### Preserve Quality

```python
# Maximum quality, lossless
config = ProcessingConfig(
    width=3000,
    output_format=ImageFormat.PNG,  # Lossless
    quality=100,
    preserve_metadata=True,  # Keep EXIF data
    optimize=False  # Don't compress
)

result = processor.batch_resize("photos", "high_quality", config)
```

### Progress Tracking

```python
def on_progress(current: int, total: int, filename: str):
    percent = (current / total) * 100
    print(f"[{percent:.1f}%] Processing: {filename}")

result = processor.batch_resize(
    "photos",
    "output",
    config,
    progress_callback=on_progress
)

print(f"Success rate: {result.success_rate:.1f}%")
```

## 🛠️ Development

### Setup Development Environment

```bash
# Clone repository
git clone https://github.com/Harshith073/batch-image-resizer.git
cd batch-image-resizer

# Run setup script (Linux/macOS)
./scripts/setup_dev.sh

# Or manually
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -e ".[dev,gui]"
pre-commit install
```

### Makefile Commands

```bash
make help          # Show all commands
make install       # Install package
make dev           # Setup development environment
make test          # Run tests with coverage
make lint          # Run all linters
make format        # Format code
make security      # Run security checks
make docker-build  # Build Docker image
make ci            # Run all CI checks locally
```

### Running Tests

```bash
# Run all tests with coverage
pytest

# Run specific test file
pytest tests/test_processor.py

# Run with verbose output
pytest -v

# Run fast (no coverage)
pytest -x --no-cov
```

### Code Quality

```bash
# Format code
black src/ tests/
isort src/ tests/
ruff check --fix src/ tests/

# Type checking
mypy src/

# Security scan
bandit -r src/
safety check
```

## 📊 Performance

See [BENCHMARKS.md](BENCHMARKS.md) for detailed performance metrics.

**Quick Stats:**
- **Speed**: 50-200 images/second (depending on settings)
- **Memory**: < 100MB for typical batches
- **Scalability**: Linear scaling to 10,000+ images
- **Efficiency**: 33% faster than v1.0.0

## 🔒 Security

- ✅ **Input Validation**: Path traversal prevention
- ✅ **Dependency Scanning**: Automated with Safety & Snyk
- ✅ **Code Analysis**: Bandit & CodeQL
- ✅ **Docker Security**: Non-root user, read-only filesystem
- ✅ **OWASP Compliance**: Follows security best practices

## 🧪 Testing

- **Test Coverage**: 90%+ with pytest
- **CI/CD**: GitHub Actions (Linux, Windows, macOS)
- **Matrix Testing**: Python 3.9, 3.10, 3.11, 3.12
- **Security Scanning**: Automated vulnerability detection
- **Performance**: Benchmark suite included

## 🐳 Docker

```bash
# Build production image
docker build -t batch-resizer .

# Run with Docker Compose
docker-compose up

# Development environment
docker-compose run --rm batch-resizer-dev bash
```

**Image Features:**
- Multi-stage build (optimized size)
- Non-root user (security)
- Health checks
- Volume support
- Environment configuration

## 📝 Changelog

See [CHANGELOG.md](CHANGELOG.md) for version history and migration guides.

## 🤝 Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Pillow](https://python-pillow.org/) - Python Imaging Library
- [Click](https://click.palletsprojects.com/) - CLI framework
- [Rich](https://rich.readthedocs.io/) - Terminal formatting
- [Pydantic](https://pydantic.dev/) - Data validation
- [structlog](https://www.structlog.org/) - Structured logging

## 📞 Support

- **Documentation**: [README.md](README.md)
- **Examples**: [examples/](examples/)
- **Issues**: [GitHub Issues](https://github.com/Harshith073/batch-image-resizer/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Harshith073/batch-image-resizer/discussions)

## ⭐ Star History

If you find this project useful, please consider giving it a star! ⭐

---

<div align="center">

**Built with ❤️ using Python, Pillow, and modern best practices**

[⬆ Back to Top](#-batch-image-resizer)

</div>
