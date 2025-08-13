#!/bin/bash

echo "🌐 Starting FULLY DECENTRALIZED Multi-Agent System Workers..."
echo "============================================================"

echo ""
echo "📥 Starting SHARED FETCHERS queue (peer-to-peer coordination)..."
echo "   - Reddit Fetcher (decentralized)"
echo "   - MarketAux Fetcher (decentralized)" 
echo "   - Price Fetcher (decentralized)"
echo "   - All discover peers and coordinate autonomously"
celery -A app_decentralized.celery_app_decentralized worker --loglevel=info --queues=shared_fetchers --concurrency=3 &

echo ""
echo "🔍 Starting SHARED ANALYZERS queue (peer-to-peer collaboration)..."
echo "   - Reddit Sentiment Analyzer (decentralized)"
echo "   - MarketAux Sentiment Analyzer (decentralized)"
echo "   - Price Forecaster (decentralized)"
echo "   - All collaborate and share insights autonomously"
celery -A app_decentralized.celery_app_decentralized worker --loglevel=info --queues=shared_analyzers --concurrency=3 &

echo ""
echo "🔗 Starting SHARED COORDINATION queue (decentralized consensus)..."
echo "   - Decentralized Coordinator (peer agent, not controller)"
echo "   - Cross-group coordination and consensus building"
celery -A app_decentralized.celery_app_decentralized worker --loglevel=info --queues=shared_coordination --concurrency=2 &

echo ""
echo "✅ All DECENTRALIZED workers started!"
echo ""
echo "🏗️  ARCHITECTURE:"
echo "   - Fetchers: DECENTRALIZED (peer discovery + coordination)"
echo "   - Analyzers: DECENTRALIZED (peer collaboration + insight sharing)"
echo "   - Coordinator: DECENTRALIZED (peer agent, not central controller)"
echo ""
echo "🔗 KEY FEATURES:"
echo "   - NO central controller - fully autonomous agents"
echo "   - Peer-to-peer communication throughout"
echo "   - Autonomous peer discovery and coordination"
echo "   - Decentralized consensus building"
echo "   - Self-organizing network structure"
echo ""
echo "📊 Monitor workers with: celery -A app_decentralized.celery_app_decentralized inspect active"
echo "🛑 Stop all workers with: pkill -f 'celery.*worker'"
echo ""
echo "🧪 Test with: python test_decentralized_architecture.py"
echo ""
echo "🌐 This is a TRUE DECENTRALIZED system - no single point of control!" 