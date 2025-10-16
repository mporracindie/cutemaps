.PHONY: help install start stop clean docker-build docker-up docker-down

help:
	@echo "Available commands:"
	@echo "  make install       - Install all dependencies (backend + frontend)"
	@echo "  make start         - Start both backend and frontend servers"
	@echo "  make stop          - Stop all running servers"
	@echo "  make clean         - Clean generated files and caches"
	@echo "  make docker-build  - Build Docker images"
	@echo "  make docker-up     - Start application using Docker Compose"
	@echo "  make docker-down   - Stop Docker containers"

install:
	@echo "📦 Installing backend dependencies..."
	cd backend && python3 -m venv venv && . venv/bin/activate && pip install -r requirements.txt
	@echo "📦 Installing frontend dependencies..."
	cd frontend && npm install
	@echo "✅ Installation complete!"

start:
	@echo "🚀 Starting Prettymaps Web Application..."
	@./start.sh

stop:
	@echo "🛑 Stopping servers..."
	@pkill -f "uvicorn main:app" || true
	@pkill -f "react-scripts start" || true
	@echo "✅ Servers stopped"

clean:
	@echo "🧹 Cleaning up..."
	rm -rf backend/__pycache__
	rm -rf backend/venv
	rm -rf backend/generated_maps/*
	rm -rf frontend/node_modules
	rm -rf frontend/build
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	@echo "✅ Cleanup complete"

docker-build:
	@echo "🐳 Building Docker images..."
	docker-compose build
	@echo "✅ Docker images built"

docker-up:
	@echo "🐳 Starting application with Docker Compose..."
	docker-compose up -d
	@echo "✅ Application is running"
	@echo "📍 Frontend: http://localhost:3000"
	@echo "📍 Backend: http://localhost:8000"

docker-down:
	@echo "🐳 Stopping Docker containers..."
	docker-compose down
	@echo "✅ Containers stopped"

test-backend:
	@echo "🧪 Testing backend..."
	cd backend && . venv/bin/activate && python -m pytest

lint-backend:
	@echo "🔍 Linting backend..."
	cd backend && . venv/bin/activate && flake8 .

lint-frontend:
	@echo "🔍 Linting frontend..."
	cd frontend && npm run lint

