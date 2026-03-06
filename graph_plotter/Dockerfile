# Use an official Python runtime as a parent image
FROM python:3.10-slim

# Install system dependencies for Tkinter and Matplotlib
RUN apt-get update && apt-get install -y \
    python3-tk \
    tk-dev \
    libfreetype6-dev \
    libpng-dev \
    libxft-dev \
    && rm -rf /var/lib/apt/lists/*

# Set the working directory in the container
WORKDIR /app

# Copy requirements.txt first to leverage Docker cache
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the current directory contents into the container at /app
COPY . .

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV DISPLAY=:0

# Command to run the application
# Note: For GUI apps, you will need to map the display (e.g., -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix)
CMD ["python", "graph_plotter.py"]
