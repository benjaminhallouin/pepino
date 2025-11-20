# syntax=docker/dockerfile:1
FROM python:3.10-slim

LABEL maintainer="Benjamin Hallouin <benjamin.hallouin@gmail.com>"
LABEL description="Professional timesheet generator for creating beautiful PDF activity reports"

WORKDIR /app

# Install system dependencies for reportlab and install package
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    gcc \
    libc6-dev \
    && rm -rf /var/lib/apt/lists/* \
    && mkdir -p /output

# Copy project files
COPY pyproject.toml README.md ./
COPY src/ ./src/

# Install the package
RUN pip install --no-cache-dir -e .

WORKDIR /output

ENTRYPOINT ["pepino"]
CMD ["--help"]
