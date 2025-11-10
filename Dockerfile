# Multi-stage Dockerfile for Batch Image Resizer
# Optimized for size and security

# Stage 1: Builder
FROM python:3.11-slim as builder

LABEL maintainer="Batch Image Resizer Contributors"
LABEL description="Professional-grade batch image resizer - Builder stage"

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies for building
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    g++ \
    libjpeg-dev \
    zlib1g-dev \
    libpng-dev \
    libwebp-dev \
    && rm -rf /var/lib/apt/lists/*

# Create virtual environment
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Copy requirements
WORKDIR /app
COPY pyproject.toml ./
COPY src/ src/

# Install Python dependencies
RUN pip install --upgrade pip setuptools wheel && \
    pip install -e .

# Stage 2: Runtime
FROM python:3.11-slim

LABEL maintainer="Batch Image Resizer Contributors"
LABEL description="Professional-grade batch image resizer - Production image"

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PATH="/opt/venv/bin:$PATH"

# Install runtime dependencies only
RUN apt-get update && apt-get install -y --no-install-recommends \
    libjpeg62-turbo \
    zlib1g \
    libpng16-16 \
    libwebp7 \
    && rm -rf /var/lib/apt/lists/*

# Create non-root user for security
RUN useradd -m -u 1000 -s /bin/bash appuser && \
    mkdir -p /app /data/input /data/output && \
    chown -R appuser:appuser /app /data

# Copy virtual environment from builder
COPY --from=builder --chown=appuser:appuser /opt/venv /opt/venv

# Copy application code
WORKDIR /app
COPY --chown=appuser:appuser src/ src/

# Switch to non-root user
USER appuser

# Set working directory for data
WORKDIR /data

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import batch_image_resizer; print('OK')" || exit 1

# Default command (CLI)
ENTRYPOINT ["batch-resize"]
CMD ["--help"]

# Volume for input/output data
VOLUME ["/data/input", "/data/output"]

# Metadata
ARG VERSION=2.0.0
LABEL version="${VERSION}"
LABEL org.opencontainers.image.title="Batch Image Resizer"
LABEL org.opencontainers.image.description="Professional-grade batch image processing tool"
LABEL org.opencontainers.image.version="${VERSION}"
LABEL org.opencontainers.image.authors="Batch Image Resizer Contributors"
LABEL org.opencontainers.image.licenses="MIT"
