# 🚀 Worker Startup Guide - Multi-Agent System

## Overview

This guide explains how to start workers for different multi-agent system architectures. Each architecture has its own startup script and worker configuration.

## 🏗️ Available Architectures

### **1. 🌐 Fully Decentralized Architecture**

**Script**: `start_decentralized_workers.sh`
**Purpose**: Peer-to-peer communication, autonomous coordination
**Workers**: 3 worker groups with shared queues

```bash
./start_decentralized_workers.sh
```

**Worker Groups**:

- **`shared_fetchers`** - Reddit, MarketAux, Price Fetchers (peer coordination)
- **`shared_analyzers`** - Sentiment Analyzers, Price Forecaster (peer collaboration)
- **`shared_coordination`** - Decentralized Coordinator (consensus building)

**Test**: `python test_decentralized_architecture.py`

---

### **2. 🔗 Autonomous Chain Architecture**

**Script**: `start_chain_workers.sh` ← **NEW!**
**Purpose**: Agents trigger each other automatically in a chain reaction
**Workers**: 3 worker groups with default queues

```bash
./start_chain_workers.sh
```

**Worker Groups**:

- **`default`** - Chain Fetchers (Reddit → MarketAux → Price)
- **`default`** - Chain Analyzers (Reddit Analysis → MarketAux Analysis → Price Forecasting)
- **`default`** - Chain Aggregator (final step)

**Test**: `python test_autonomous_chain.py`

---

### **3. 🔄 Hybrid Decentralized Architecture**

**Script**: `start_hybrid_workers.sh`
**Purpose**: Mixed approach - some decentralization, some centralization
**Workers**: 3 worker groups with mixed coordination

```bash
./start_hybrid_workers.sh
```

**Worker Groups**:

- **`fetchers`** - Fetchers coordinate with each other (decentralized)
- **`analyzers`** - Analyzers coordinate with each other (decentralized)
- **`aggregator`** - Centralized aggregator (final coordination)

**Test**: `python test_hybrid_decentralized.py`

---

### **4. 🎯 Centralized Architecture**

**Script**: `start_centralized_workers.sh` (can be created)
**Purpose**: Central controller orchestrates everything
**Workers**: Individual queues for each agent

```bash
# Manual startup for centralized
celery -A app.celery_app worker --loglevel=info --queues=reddit,marketaux,price_fetcher,analyzer_reddit,analyzer_marketaux,price_forecaster,price_aggregator --concurrency=1
```

**Test**: `python test_centralized.py`

---

### **5. 📊 Sequential Architecture**

**Script**: Uses existing `app.celery_app` workers
**Purpose**: Sequential execution, baseline performance
**Workers**: Any existing workers can handle sequential tasks

```bash
# Use existing workers
celery -A app.celery_app worker --loglevel=info --queues=default --concurrency=1
```

**Test**: `python test_sequential.py`

---

## 🚀 How to Use

### **Choose Your Architecture:**

1. **Want peer-to-peer coordination?** → `./start_decentralized_workers.sh`
2. **Want autonomous chain reaction?** → `./start_chain_workers.sh` ← **NEW!**
3. **Want hybrid approach?** → `./start_hybrid_workers.sh`
4. **Want central control?** → Manual centralized startup
5. **Want sequential baseline?** → Use existing workers

### **Start Workers:**

```bash
# For autonomous chain (NEW!)
./start_chain_workers.sh

# For decentralized
./start_decentralized_workers.sh

# For hybrid
./start_hybrid_workers.sh
```

### **Test Your Architecture:**

```bash
# Test autonomous chain
python test_autonomous_chain.py

# Test decentralized
python test_decentralized_architecture.py

# Test hybrid
python test_hybrid_decentralized.py

# Test centralized
python test_centralized.py

# Test sequential
python test_sequential.py
```

---

## 🔧 Worker Configuration Details

### **Autonomous Chain Workers** (`start_chain_workers.sh`):

- **Queue**: `default` (all agents share the same queue)
- **Concurrency**: 3 for fetchers/analyzers, 1 for aggregator
- **Behavior**: Agents automatically trigger each other
- **Control**: No external controller needed

### **Decentralized Workers** (`start_decentralized_workers.sh`):

- **Queues**: `shared_fetchers`, `shared_analyzers`, `shared_coordination`
- **Concurrency**: 3 for each group
- **Behavior**: Peer-to-peer communication and coordination
- **Control**: Decentralized consensus building

### **Hybrid Workers** (`start_hybrid_workers.sh`):

- **Queues**: `fetchers`, `analyzers`, `aggregator`
- **Concurrency**: 3 for groups, 1 for aggregator
- **Behavior**: Group coordination + centralized aggregation
- **Control**: Mixed approach

---

## 📊 Monitoring and Control

### **Check Worker Status:**

```bash
# For chain agents
celery -A app.celery_app inspect active

# For decentralized
celery -A app_decentralized.celery_app_decentralized inspect active
```

### **Stop All Workers:**

```bash
pkill -f 'celery.*worker'
```

### **Monitor Queues:**

```bash
celery -A app.celery_app inspect stats
```

---

## 🎯 Key Differences

| Architecture         | Control | Coordination       | Agent Behavior        |
| -------------------- | ------- | ------------------ | --------------------- |
| **Autonomous Chain** | None    | Chain reaction     | Trigger next agent    |
| **Decentralized**    | None    | Peer-to-peer       | Coordinate with peers |
| **Hybrid**           | Mixed   | Group + Central    | Group coordination    |
| **Centralized**      | Full    | Central controller | Follow controller     |
| **Sequential**       | Manual  | Sequential         | Execute in order      |

---

## 🚀 Quick Start Examples

### **Start Autonomous Chain:**

```bash
./start_chain_workers.sh
python test_autonomous_chain.py
```

### **Start Decentralized:**

```bash
./start_decentralized_workers.sh
python test_decentralized_architecture.py
```

### **Start Hybrid:**

```bash
./start_hybrid_workers.sh
python test_hybrid_decentralized.py
```

---

## ⚠️ Important Notes

1. **Only run ONE architecture at a time** - don't mix workers
2. **Stop previous workers** before starting new ones
3. **Check Redis is running** before starting workers
4. **Each architecture has different queue structures**
5. **Chain agents use `default` queue** for simplicity

---

## 🔗 Architecture Summary

- **🔗 Autonomous Chain**: Agents trigger each other automatically
- **🌐 Decentralized**: Peer-to-peer coordination and consensus
- **🔄 Hybrid**: Mixed decentralization and centralization
- **🎯 Centralized**: Full central control
- **📊 Sequential**: Baseline sequential execution

Choose the architecture that best fits your research needs! 🎓
