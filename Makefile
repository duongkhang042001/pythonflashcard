.PHONY: install run setup venv docker-build docker-up docker-down docker-logs

# Environment variables
VENV = venv
PYTHON = $(VENV)/bin/python3
PIP = $(VENV)/bin/pip

# Default target
default: setup

# Create virtual environment
venv:
	python -m venv $(VENV)

# Install dependencies
install: venv
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

# Set up the project
setup: install
	@echo "Project setup completed successfully"

# Run the application
run:
	@echo "Starting FastAPI application..."
	$(PYTHON) main.py

# Docker commands
docker-build:
	docker-compose build

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f

# Display help
help:
	@echo "Makefile commands for the project:"
	@echo "make setup       : Set up the project (virtual environment and package installation)"
	@echo "make install     : Install dependencies"
	@echo "make run         : Run the web application"
	@echo "make venv        : Create virtual environment only"
	@echo "make docker-build: Build Docker images"
	@echo "make docker-up   : Start Docker containers"
	@echo "make docker-down : Stop Docker containers"
	@echo "make docker-logs : View Docker container logs"
