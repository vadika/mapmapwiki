#!/bin/bash

# Wikimapia Proxy Startup Script

echo "Starting Wikimapia Proxy..."

# Check if Docker is installed
if ! command -v docker &> /dev/null
then
    echo "Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if docker-compose is installed
if ! command -v docker-compose &> /dev/null
then
    echo "docker-compose is not installed. Please install docker-compose first."
    exit 1
fi

# Check if API key is set in docker-compose.yml
if grep -q "your_api_key_here" docker-compose.yml; then
    echo "Please update the WIKIMAPIA_API_KEY in docker-compose.yml with your actual API key."
    echo "You can get an API key from https://wikimapia.org/api/"
    exit 1
fi

# Build and start the containers
echo "Building and starting containers..."
docker-compose up --build

echo "Wikimapia Proxy is now running at http://localhost:8000"