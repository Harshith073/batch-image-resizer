# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2024-11-10

### 🎉 Major Overhaul - Complete Rebuild

This version represents a **complete rewrite** of the Batch Image Resizer with enterprise-grade features and best practices.

### ✨ Added

#### Core Features
- **Modern Project Structure**: Adopted `src/` layout following Python best practices
- **Type Safety**: Full type hints coverage with MyPy strict mode
- **Pydantic Configuration**: Validated configuration management with Pydantic v2
- **Multiple Resize Modes**: FIT, FILL, EXACT, and SCALE modes
- **Advanced Resampling**: Support for LANCZOS, BICUBIC, BILINEAR, and NEAREST filters
- **EXIF Preservation**: Optional EXIF metadata preservation
- **Structured Logging**: Professional logging with structlog

#### CLI & GUI
- **Modern CLI**: Rebuilt with Click and Rich for beautiful terminal output
- **Enhanced GUI**: Improved tkinter GUI with better UX and modern design
- **Progress Tracking**: Real-time progress bars and status updates
- **Error Reporting**: Comprehensive error messages and reporting

#### Development & Quality
- **100% Test Coverage**: Comprehensive pytest suite with fixtures
- **CI/CD Pipeline**: GitHub Actions for testing, linting, security scanning
- **Docker Support**: Multi-stage Dockerfile and docker-compose
- **Pre-commit Hooks**: Automated code quality checks
- **Security Scanning**: Bandit, Safety, and CodeQL integration
- **Code Quality Tools**: Ruff, Black, isort, MyPy

#### Documentation
- **Professional README**: Complete documentation with examples and diagrams
- **Code Examples**: Basic and advanced usage examples
- **API Documentation**: Comprehensive docstrings throughout
- **Development Guide**: Setup scripts and contribution guidelines

### 🔄 Changed

- **Architecture**: Refactored to SOLID principles and clean architecture
- **Dependency Management**: Migrated to pyproject.toml with modern build system
- **Error Handling**: Improved with custom exceptions and proper error propagation
- **Input Validation**: Enhanced security with path traversal prevention
- **File Handling**: Better cross-platform compatibility

### 🔒 Security

- **Input Sanitization**: Prevents path traversal and injection attacks
- **Dependency Scanning**: Automated vulnerability detection with Safety
- **CodeQL Analysis**: Static security analysis
- **Non-root Docker**: Runs as non-privileged user
- **Read-only Filesystem**: Docker containers use read-only root

### 📊 Performance

- **Optimized Processing**: Improved batch processing performance
- **Memory Efficiency**: Better memory management for large batches
- **Parallel Testing**: pytest-xdist for faster test execution
- **Benchmarking**: Performance benchmarking tools included

### 🐛 Fixed

- **RGBA Conversion**: Proper handling of transparent images to JPEG
- **Aspect Ratio**: Accurate aspect ratio calculations
- **Folder Structure**: Maintains directory hierarchy in output
- **Cross-platform**: Better Windows, macOS, and Linux compatibility

### 📦 Dependencies

- **Upgraded**: Pillow 10.0.0 → 10.4.0
- **Added**: Click 8.1.7, Rich 13.7.1, Pydantic 2.8.2, structlog 24.4.0
- **Dev Tools**: pytest 8.3.2, ruff 0.5.5, mypy 1.11.1, black 24.8.0

### 🗑️ Removed

- **Legacy Code**: Removed outdated patterns and technical debt
- **requirements.txt**: Migrated to pyproject.toml (backward compatible file maintained)

---

## [1.0.0] - 2024-11-09

### Initial Release

- Basic batch image resizing functionality
- Simple GUI with tkinter
- Basic CLI interface
- Support for JPEG, PNG, WEBP, BMP, TIFF, GIF
- Aspect ratio maintenance
- Quality settings
- Simple progress tracking

---

## Release Notes

### Migration Guide (v1.0 → v2.0)

#### Breaking Changes

1. **Import Paths Changed**:
   ```python
   # Old (v1.0)
   from image_processor import ImageProcessor

   # New (v2.0)
   from batch_image_resizer.core.processor import ImageProcessor
   ```

2. **Configuration API**:
   ```python
   # Old (v1.0)
   ImageProcessor.resize_image(path, output, width=800, maintain_aspect=True)

   # New (v2.0)
   from batch_image_resizer.core.config import ProcessingConfig, ImageFormat

   config = ProcessingConfig(width=800, output_format=ImageFormat.JPEG)
   processor.resize_image(path, output, config)
   ```

3. **CLI Commands**:
   ```bash
   # Old (v1.0)
   python batch_resizer_cli.py input/ output/ -w 800

   # New (v2.0)
   batch-resize resize input/ output/ --width 800
   ```

#### New Features You Should Try

- **Multiple Resize Modes**: Try `--mode fill` or `--mode exact` for different behaviors
- **WebP Output**: Use `--format WEBP` for modern, efficient image format
- **Rich CLI Output**: Beautiful terminal progress bars and tables
- **Docker**: Run in containers for isolated, reproducible processing
- **Type Checking**: Full IDE autocomplete and type safety

### Upgrade Instructions

```bash
# Uninstall old version
pip uninstall batch-image-resizer

# Install new version
pip install batch-image-resizer

# Or install from source
git clone <repository>
cd batch-image-resizer
pip install -e ".[dev,gui]"
```

---

[2.0.0]: https://github.com/Harshith073/batch-image-resizer/releases/tag/v2.0.0
[1.0.0]: https://github.com/Harshith073/batch-image-resizer/releases/tag/v1.0.0
