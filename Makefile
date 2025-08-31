# =============================================================================
# NeoSapients Backend Makefile
# =============================================================================
# Easy commands to manage the NeoSapients backend API service
# =============================================================================

.PHONY: help start stop restart logs clean dev health test status db-start db-stop db-reset

# Default target
help:
	@echo "🚀 NeoSapients Backend Management Commands"
	@echo "========================================="
	@echo ""
	@echo "📋 Quick Commands:"
	@echo "  make start          - Start all services (Docker)"
	@echo "  make stop           - Stop all services"
	@echo "  make restart        - Restart all services"
	@echo "  make logs           - View service logs"
	@echo ""
	@echo "🔍 Status & Testing:"
	@echo "  make health         - Check API health status"
	@echo "  make test           - Test basic API endpoints"
	@echo "  make status         - Show all service statuses"
	@echo ""
	@echo "🧹 Maintenance:"
	@echo "  make clean          - Clean up temporary files"
	@echo "  make dev            - Start backend locally (development)"
	@echo ""
	@echo "🗄️  Database Commands:"
	@echo "  make db-start       - Start PostgreSQL database only"
	@echo "  make db-stop        - Stop PostgreSQL database"
	@echo "  make db-reset       - Reset database (remove all data)"
	@echo ""

# =============================================================================
# Docker Commands
# =============================================================================

start:
	@echo "🚀 Starting NeoSapients Backend Server..."
	@cd . && source venv/bin/activate && python -m uvicorn main:app --host 0.0.0.0 --port 8000

stop:
	@echo "🛑 Stopping backend server..."
	@pkill -f "uvicorn main:app" || echo "No backend server running"

restart: stop
	@echo "⏳ Waiting for server to stop..."
	@sleep 2
	@$(MAKE) start

logs:
	@echo "📋 Backend Logs:"
	@echo "Logs are displayed in the terminal where you started the server"

# =============================================================================
# Status & Testing Commands
# =============================================================================

health:
	@echo "🔍 Checking API Health..."
	@curl -f http://localhost:8000/health && echo "✅ API is healthy" || echo "❌ API is not healthy"

test:
	@echo "🧪 Testing API Endpoints..."
	@echo "Testing health endpoint..."
	@curl -f http://localhost:8000/health && echo "✅ Health endpoint OK" || echo "❌ Health endpoint failed"
	@echo "Testing docs endpoint..."
	@curl -f http://localhost:8000/docs && echo "✅ Docs endpoint OK" || echo "❌ Docs endpoint failed"
	@echo "Testing database discovery..."
	@curl -f http://localhost:8000/api/v1/database/discover && echo "✅ Database discovery OK" || echo "❌ Database discovery failed"

status:
	@echo "📊 Backend Status:"
	@if pgrep -f "uvicorn main:app" > /dev/null; then \
		echo "✅ Backend server is running"; \
		curl -f http://localhost:8000/health && echo "✅ API is healthy" || echo "❌ API is not responding"; \
	else \
		echo "❌ Backend server is not running"; \
	fi

# =============================================================================
# Maintenance Commands
# =============================================================================

clean:
	@echo "🧹 Cleaning up..."
	@pkill -f "uvicorn main:app" || echo "No backend server running"
	@find . -type f -name "*.pyc" -delete
	@find . -type d -name "__pycache__" -delete
	@echo "✅ Cleanup complete"

# =============================================================================
# Database Commands
# =============================================================================

db-start:
	@echo "🗄️ Starting PostgreSQL database..."
	@docker-compose up -d postgres redis

db-stop:
	@echo "🛑 Stopping PostgreSQL database..."
	@docker-compose down

db-reset:
	@echo "🔄 Resetting database (removing all data)..."
	@docker-compose down -v
	@docker-compose up -d postgres redis

# =============================================================================
# Local Development (without Docker)
# =============================================================================

dev:
	@echo "🔄 Starting NeoSapients Backend Server (Local Development)..."
	@if [ ! -d "venv" ]; then \
		echo "Creating virtual environment..."; \
		python3 -m venv venv; \
	fi
	@echo "🧹 Ensuring no orphan dev server is running (freeing port 8000)..."
	@pkill -f "uvicorn main:app" >/dev/null 2>&1 || true
	@PID=$$(lsof -ti tcp:8000); if [ -n "$$PID" ]; then echo "Killing process on 8000: $$PID"; kill -9 $$PID >/dev/null 2>&1 || true; fi
	@echo "Installing/updating dependencies..."
	@venv/bin/pip install -r requirements.txt > /dev/null 2>&1
	@echo "Starting backend server with auto-reload..."
	@venv/bin/python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
