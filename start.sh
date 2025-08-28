#!/bin/bash

# GenAI Training Hub - Quick Start Script

echo "🤖 Starting GenAI Training Hub..."
echo ""

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker first."
    exit 1
fi

# Create data directory if it doesn't exist
mkdir -p data

echo "🔨 Building and starting the application..."
docker-compose up --build -d

echo ""
echo "⏳ Waiting for the application to start..."
sleep 10

# Check if the application is running
if curl -s http://localhost:8123/ > /dev/null; then
    echo "✅ Application is running successfully!"
    echo ""
    echo "🎯 Demo Login Options:"
    echo "   👑 Admin: admin@company.com"
    echo "   💻 Developer: john.developer@company.com"
    echo "   📋 Project Manager: david.pm@company.com"
    echo "   📊 Business Analyst: anna.ba@company.com"
    echo "   👥 HR Professional: jennifer.hr@company.com"
    echo ""
    echo "🌐 Access the application at: http://localhost:8123"
    echo "📚 API Documentation at: http://localhost:8123/docs"
    echo ""
    echo "🔧 Admin Dashboard Features:"
    echo "   - Use 'Seed Demo Data' button to initialize with sample content"
    echo "   - View analytics and engagement reports"
    echo "   - Export user and course data"
    echo ""
    echo "💡 To stop: docker-compose down"
    echo "🔄 To restart: docker-compose restart"
    echo "📋 To view logs: docker-compose logs -f"
else
    echo "❌ Application failed to start. Check the logs:"
    docker-compose logs
    echo ""
    echo "Common issues:"
    echo "- Port 8000 might be in use"
    echo "- Docker might need more memory"
    echo "- Check firewall settings"
fi