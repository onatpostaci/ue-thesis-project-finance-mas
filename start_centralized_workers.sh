#!/bin/bash

echo "🚀 Starting Celery Workers for CENTRALIZED Architecture"
echo "=================================================="

# Kill any existing Celery processes
echo "🔄 Stopping any existing Celery workers..."
pkill -f "celery worker" || true
sleep 2

# Start workers for centralized architecture
echo "📊 Starting workers for centralized coordination..."

# Start a single worker for all tasks (centralized control)
echo "🏗️  Starting centralized worker (handles all agent tasks)..."
celery -A app.celery_app worker --loglevel=info --queues=default,fetchers,analyzers,aggregator --concurrency=4 --hostname=centralized_worker@%h &

# Wait a moment for workers to start
sleep 3

echo "✅ Centralized workers started successfully!"
echo "📋 Worker queues: default, fetchers, analyzers, aggregator"
echo "🔧 Concurrency: 4 processes per worker"
echo ""
echo "💡 To stop workers: pkill -f 'celery worker'"
echo "📊 To monitor: celery -A app.celery_app monitor"
echo "🌐 To check status: celery -A app.celery_app inspect active" 