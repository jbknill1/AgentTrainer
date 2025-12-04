FROM python:3.11-slim-bullseye

# avoid interactive tz prompts
ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    cmake \
    git \
    wget \
    libgl1-mesa-glx \
    libx11-6 \
    libsdl2-2.0-0 \
    libsndfile1 \
    python3-dev \
    libfreetype6-dev \
    libpng-dev \
    pkg-config \
    swig \
    xvfb \
    x11-utils \
 && rm -rf /var/lib/apt/lists/*

# pip basics
RUN pip install --upgrade pip setuptools wheel

# Copy project files before switching user
COPY . /workspace

# Install project requirements
RUN pip install -r /workspace/requirements.txt

# create a non-root user (optional)
RUN useradd -m devuser
RUN chown -R devuser:devuser /workspace
WORKDIR /workspace
USER devuser
