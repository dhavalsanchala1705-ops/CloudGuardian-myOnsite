# Makefile for CloudGuardian Sentinel

.PHONY: all install run test clean

all: install

install:
	@echo "Installing dependencies..."
	pip install -r backend/requirements.txt

run:
	@echo "Starting the FastAPI backend..."
	uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --reload

test:
	@echo "Running tests..."
	pytest backend/tests

clean:
	@echo "Cleaning up..."
	find . -type d -name "__pycache__" -exec rm -r {} +
	rm -rf backend/*.pyc
	rm -rf backend/**/*.pyc
	rm -rf frontend/node_modules
	rm -rf frontend/dist

docker:
	@echo "Building Docker images..."
	docker-compose build

docker-up:
	@echo "Starting Docker containers..."
	docker-compose up

docker-down:
	@echo "Stopping Docker containers..."
	docker-compose down