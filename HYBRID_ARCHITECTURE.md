# 🏗️ Hybrid Multi-Agent System Architecture

## Overview

This system has been transformed from a **centralized** to a **hybrid decentralized-centralized** architecture, providing better scalability, fault tolerance, and autonomous coordination.

## 🏛️ Architecture Components

### 1. 📥 **DECENTRALIZED FETCHERS GROUP**

- **Queue**: `fetchers` (shared)
- **Agents**:
  - Reddit Fetcher
  - MarketAux Fetcher
  - Price Fetcher
- **Behavior**:
  - Peer-to-peer communication
  - Autonomous coordination
  - Shared data strategies
  - No central controller needed

### 2. 🔍 **DECENTRALIZED ANALYZERS GROUP**

- **Queue**: `analyzers` (shared)
- **Agents**:
  - Reddit Sentiment Analyzer
  - MarketAux Sentiment Analyzer
  - Price Forecaster
- **Behavior**:
  - Peer-to-peer communication
  - Collaborative analysis
  - Shared insights
  - Autonomous decision making

### 3. 🎯 **CENTRALIZED AGGREGATOR**

- **Queue**: `aggregator` (individual)
- **Agent**: Price Aggregator
- **Behavior**:
  - Final coordination
  - Unified decision making
  - Result aggregation
  - Central oversight

## 🔄 How It Works

### **Before (Centralized)**

```
Controller → Reddit Fetcher → Controller → MarketAux Fetcher → Controller → Analyzer → Controller → Aggregator
```

### **After (Hybrid)**

```
Reddit Fetcher ←→ MarketAux Fetcher ←→ Price Fetcher
       ↓              ↓              ↓
Reddit Analyzer ←→ MarketAux Analyzer ←→ Price Forecaster
       ↓              ↓              ↓
           CENTRALIZED AGGREGATOR
```

## 🚀 Benefits

### **Decentralized Groups**

- ✅ **Autonomous coordination** between similar agents
- ✅ **Better fault tolerance** - if one agent fails, others continue
- ✅ **Scalability** - easy to add more agents to groups
- ✅ **Eliminates single point of failure** within groups

### **Centralized Aggregator**

- ✅ **Unified output** - single source of truth
- ✅ **Strategic oversight** - final decision making
- ✅ **Quality control** - ensures consistency
- ✅ **Simplified integration** - one endpoint for results

## 🛠️ How to Use

### **Start Workers**

```bash
# Option 1: Use the startup script
./start_hybrid_workers.sh

# Option 2: Start manually
# Terminal 1 - Fetchers (decentralized)
celery -A app.celery_app worker --loglevel=info --queues=fetchers --concurrency=3

# Terminal 2 - Analyzers (decentralized)
celery -A app.celery_app worker --loglevel=info --queues=analyzers --concurrency=3

# Terminal 3 - Aggregator (centralized)
celery -A app.celery_app worker --loglevel=info --queues=aggregator --concurrency=1
```

### **Test the System**

```bash
# Test hybrid architecture
python test_hybrid_decentralized.py

# Test original centralized architecture (for comparison)
python test_hybrid_seq.py
```

## 🔧 Configuration

### **Queue Structure**

```python
# Decentralized groups share queues
"fetchers"     # Reddit, MarketAux, Price Fetchers
"analyzers"    # Sentiment Analyzers, Price Forecaster

# Centralized aggregator has its own queue
"aggregator"   # Price Aggregator only
```

### **Agent Coordination**

Each agent in a decentralized group automatically:

1. **Executes its task**
2. **Notifies other agents** via coordination tasks
3. **Receives coordination signals** from peers
4. **Adjusts behavior** based on peer feedback

## 📊 Monitoring

### **Check Worker Status**

```bash
celery -A app.celery_app inspect active
```

### **Monitor Queues**

```bash
celery -A app.celery_app inspect stats
```

### **View Task Results**

```bash
celery -A app.celery_app inspect reserved
```

## 🔄 Migration from Centralized

### **What Changed**

1. **Queue structure** - from individual queues to shared groups
2. **Agent communication** - added coordination tasks
3. **Architecture pattern** - from controller-driven to peer-driven
4. **Worker deployment** - from 7 workers to 3 worker groups

### **What Stayed the Same**

1. **Agent functionality** - core logic unchanged
2. **Data flow** - same inputs/outputs
3. **API interfaces** - same task signatures
4. **Result format** - same output structure

## 🎯 Use Cases

### **Best For**

- **High availability** requirements
- **Scalable** agent deployment
- **Fault-tolerant** systems
- **Autonomous** agent behavior
- **Complex coordination** scenarios

### **Consider Centralized If**

- **Simple workflows** with few agents
- **Tight control** requirements
- **Sequential processing** needs
- **Limited resources** for coordination

## 🚧 Future Enhancements

1. **Dynamic agent discovery** within groups
2. **Load balancing** between agents
3. **Adaptive coordination** strategies
4. **Cross-group communication** protocols
5. **Performance metrics** for coordination
