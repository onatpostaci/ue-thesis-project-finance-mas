# Multi-Agent Stock Insight System

A comprehensive multi-agent system for stock analysis using different architectural patterns with Celery for distributed task execution.

## 🏗️ Architectural Patterns

This project implements and compares multiple architectural patterns for multi-agent coordination:

### 1. **Centralized Architecture** (`test_centralized.py`)

- Single controller orchestrates all agent tasks
- Sequential execution with centralized coordination
- Best for: Simple workflows, easy debugging, predictable execution

### 2. **Hybrid Decentralized-Centralized** (`test_hybrid_seq.py`)

- Decentralized groups (fetchers, analyzers) with peer-to-peer coordination
- Centralized aggregator for final results
- Best for: Balanced approach, peer coordination + centralized control

### 3. **Fully Decentralized** (`test_decentralized_architecture.py`)

- All agents operate autonomously
- Peer discovery, coordination, and consensus
- No central controller
- Best for: High autonomy, fault tolerance, distributed decision making

### 4. **Autonomous Chain** (`test_autonomous_chain.py`)

- Agents trigger each other automatically in sequence
- Self-propagating pipeline without external orchestration
- Best for: Linear workflows, minimal coordination overhead

### 5. **Decentralized Mixed-Mode** (`test_decentralized_mixed.py`)

- Parallel execution within decentralized groups
- Sequential aggregation phase
- Best for: Mixed execution patterns, parallel + sequential phases

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Redis server running
- OpenAI API key

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd ThesisProject

# Create virtual environment
python -m venv venv311
source venv311/bin/activate  # On Windows: venv311\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your OpenAI API key
```

### Start Redis

```bash
# Start Redis server (if not already running)
redis-server
```

## 🎯 Running Different Architectures

### Centralized Architecture

```bash
# Start centralized workers
./start_centralized_workers.sh

# Run centralized test
python test_centralized.py
```

### Hybrid Architecture

```bash
# Start hybrid workers
./start_hybrid_workers.sh

# Run hybrid test
python test_hybrid_seq.py
```

### Decentralized Architecture

```bash
# Start decentralized workers
./start_decentralized_workers.sh

# Run decentralized test
python test_decentralized_architecture.py
```

### Autonomous Chain

```bash
# Start chain workers
./start_chain_workers.sh

# Run chain test
python test_autonomous_chain.py
```

### Decentralized Mixed-Mode

```bash
# Start mixed-mode workers
./start_decentralized_mixed_workers.sh

# Run mixed-mode test
python test_decentralized_mixed.py
```

## 📊 Metrics and Performance

All tests use the `MetricsRecorder` utility to capture:

- Wall time
- CPU usage
- Memory usage
- Stage-specific timings
- Coordination overhead

Results are exported to CSV files in the `results/` directory.

## 🔧 Configuration

### Celery Configuration

- **Broker**: Redis
- **Result Backend**: Redis
- **Queues**: `fetchers`, `analyzers`, `aggregator`, `default`

### Agent Configuration

- **Reddit Fetcher**: Fetches Reddit posts using PRAW
- **MarketAux Fetcher**: Fetches news articles
- **Price Fetcher**: Fetches historical price data using yfinance
- **Semantic Analyzer**: Analyzes sentiment using OpenAI GPT-4
- **Price Forecaster**: Forecasts prices using scikit-learn
- **Price Aggregator**: Combines all insights for final decision

## 📁 Project Structure

```
ThesisProject/
├── app/
│   ├── agents/           # Agent implementations
│   ├── celery_app.py     # Celery configuration
│   ├── config.py         # App configuration
│   └── utils/            # Utility modules
├── app_decentralized/    # Decentralized architecture
├── results/              # Metrics CSV files
├── start_*.sh           # Worker startup scripts
├── test_*.py            # Architecture test scripts
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🧪 Testing

Each architecture can be tested independently:

```bash
# Test centralized
python test_centralized.py

# Test hybrid
python test_hybrid_seq.py

# Test decentralized
python test_decentralized_architecture.py

# Test autonomous chain
python test_autonomous_chain.py

# Test decentralized mixed-mode
python test_decentralized_mixed.py
```

## 📈 Performance Comparison

The system automatically generates CSV files with performance metrics for each architecture, allowing you to compare:

- Total execution time
- CPU utilization
- Memory usage
- Stage-specific timings
- Coordination overhead

## 🔍 Monitoring

### Celery Monitoring

```bash
# Monitor active tasks
celery -A app.celery_app inspect active

# Monitor worker status
celery -A app.celery_app inspect stats

# Monitor task results
celery -A app.celery_app monitor
```

### Redis Monitoring

```bash
# Check Redis status
redis-cli ping

# Monitor Redis operations
redis-cli monitor
```

## 🚨 Troubleshooting

### Common Issues

1. **Celery workers not starting**

   - Ensure Redis is running
   - Check virtual environment is activated
   - Verify all dependencies are installed

2. **Import errors**

   - Restart Celery workers after code changes
   - Check Python path and virtual environment

3. **Task not found errors**
   - Ensure workers are running the correct Celery app
   - Check task registration in celery_app.py

### Debug Mode

```bash
# Start workers with debug logging
celery -A app.celery_app worker --loglevel=debug
```

## 📚 Architecture Details

### Centralized Pattern

- Single controller manages all agent execution
- Sequential task execution
- Centralized error handling and retry logic

### Hybrid Pattern

- Decentralized groups coordinate peer-to-peer
- Centralized aggregator for final results
- Mixed coordination strategies

### Decentralized Pattern

- Full agent autonomy
- Peer discovery and coordination
- Distributed consensus mechanisms

### Chain Pattern

- Self-triggering agent pipeline
- Minimal coordination overhead
- Linear execution flow

### Mixed-Mode Pattern

- Parallel execution within phases
- Sequential coordination between phases
- Balanced approach to parallelism and coordination

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Celery for distributed task execution
- OpenAI for LLM integration
- Redis for message brokering and caching
- PRAW for Reddit API access
- yfinance for financial data
