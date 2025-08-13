#!/bin/bash

echo "🔗 Starting AUTONOMOUS CHAIN Multi-Agent System Workers..."
echo "========================================================="

echo ""
echo "📥 Starting CHAIN FETCHERS (autonomous chain triggering)..."
echo "   - Reddit Fetcher Chain (triggers MarketAux automatically)"
echo "   - MarketAux Fetcher Chain (triggers Price automatically)"
echo "   - Price Fetcher Chain (triggers Analysis automatically)"
echo "   - All trigger each other in sequence without controller"
celery -A app.celery_app worker --loglevel=info --queues=default --concurrency=3 &

echo ""
echo "🔍 Starting CHAIN ANALYZERS (autonomous chain triggering)..."
echo "   - Semantic Analyzer Chain (triggers next analyzer automatically)"
echo "   - Price Forecaster Chain (triggers aggregation automatically)"
echo "   - All trigger each other in sequence without controller"
celery -A app.celery_app worker --loglevel=info --queues=default --concurrency=3 &

echo ""
echo "🎯 Starting CHAIN AGGREGATOR (final chain step)..."
echo "   - Price Aggregator (receives from chain automatically)"
echo "   - Final step in the autonomous chain"
celery -A app.celery_app worker --loglevel=info --queues=default --concurrency=1 &

echo ""
echo "✅ All CHAIN workers started!"
echo ""
echo "🏗️  ARCHITECTURE:"
echo "   - Fetchers: AUTONOMOUS CHAIN (Reddit → MarketAux → Price)"
echo "   - Analyzers: AUTONOMOUS CHAIN (Reddit Analysis → MarketAux Analysis → Price Forecasting)"
echo "   - Aggregator: FINAL CHAIN STEP (receives from chain automatically)"
echo ""
echo "🔗 KEY FEATURES:"
echo "   - NO central controller - agents trigger each other automatically"
echo "   - Self-propagating chain reaction"
echo "   - True agent autonomy"
echo "   - Chain propagates independently"
echo "   - Each agent decides what to do next"
echo ""
echo "📊 Monitor workers with: celery -A app.celery_app inspect active"
echo "🛑 Stop all workers with: pkill -f 'celery.*worker'"
echo ""
echo "🧪 Test with: python test_autonomous_chain.py"
echo ""
echo "🔗 This is TRUE AGENT AUTONOMY - no controller needed!" 