#!/bin/bash

# Setup script for the FastAPI application

set -e

echo "🚀 Setting up FastAPI User Management Application..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.11 or higher."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Copy environment file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file from .env.example..."
    cp .env.example .env
    echo "⚠️  Please edit .env with your configuration!"
else
    echo "✅ .env file already exists"
fi

# Check if PostgreSQL is running (optional)
echo "🔍 Checking for PostgreSQL..."
if command -v psql &> /dev/null; then
    echo "✅ PostgreSQL found"
else
    echo "⚠️  PostgreSQL not found. You may need to install it or use Docker."
fi

# Check if Redis is running (optional)
echo "🔍 Checking for Redis..."
if command -v redis-cli &> /dev/null; then
    echo "✅ Redis found"
else
    echo "⚠️  Redis not found. You may need to install it or use Docker."
fi

echo ""
echo "✨ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file with your database and Redis configuration"
echo "2. Run database migrations: alembic upgrade head"
echo "3. (Optional) Create admin user: python scripts/create_admin.py"
echo "4. Start the application: uvicorn app.main:app --reload"
echo ""
echo "Or use Docker Compose:"
echo "1. docker-compose up -d"
echo ""
echo "📚 Documentation: http://localhost:8000/docs"
