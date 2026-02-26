# Makefile for Wikimapia Proxy

.PHONY: help build run stop test clean

help:
	@echo "Wikimapia Proxy Makefile"
	@echo ""
	@echo "Usage:"
	@echo "  make build     Build the Docker image"
	@echo "  make run       Run the proxy service"
	@echo "  make stop      Stop the proxy service"
	@echo "  make test      Test the proxy service"
	@echo "  make clean     Remove Docker containers and images"

build:
	docker-compose build

run:
	docker-compose up -d

stop:
	docker-compose down

test:
	@echo "Testing proxy..."
	python3 test_proxy.py

clean:
	docker-compose down --rmi all