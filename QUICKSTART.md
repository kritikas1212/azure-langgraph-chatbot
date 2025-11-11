# Quick Start Guide

## ✅ Step 1: Verify Setup

Run the setup verification script:

```bash
python3 check_setup.py
```

This will check if:
- All dependencies are installed ✅
- Environment variables are configured ⚠️ (you'll need to set these)

## ⚙️ Step 2: Configure Environment Variables

You need Azure credentials to run this project. Set these environment variables:

```bash
export COSMOSDB_ENDPOINT="https://your-account.documents.azure.com:443/"
export COSMOSDB_KEY="your_cosmosdb_key"
export AZURE_OPENAI_API_KEY="your_openai_api_key"
export AZURE_OPENAI_ENDPOINT="https://your-resource.openai.azure.com/"
export AZURE_OPENAI_EMBEDDINGDEPLOYMENTID="your_embedding_deployment_name"
```

**To get Azure credentials:**
1. **Cosmos DB**: Create an account at [Azure Portal](https://portal.azure.com) → Cosmos DB → Create
2. **Azure OpenAI**: Create a resource at [Azure Portal](https://portal.azure.com) → Azure OpenAI → Create
   - Deploy an embedding model (e.g., `text-embedding-ada-002`)

## 🗄️ Step 3: Initialize Database

```bash
cd src/app
python3 azure_cosmos_db.py
```

This creates the database containers and loads sample data. **Wait 10+ minutes after enabling vector search** in Cosmos DB before running this.

## 🚀 Step 4: Run the Application

### Option A: Web UI (Recommended)

```bash
cd src/app
python3 ai_chat_bot.py
```

Open the URL shown in the output (usually `http://127.0.0.1:7860`)

### Option B: CLI Mode

```bash
cd src/app
python3 multi_agent_service.py
```

## 📋 Summary

```bash
# 1. Check setup
python3 check_setup.py

# 2. Set environment variables (see Step 2 above)

# 3. Initialize database
cd src/app && python3 azure_cosmos_db.py

# 4. Run application
python3 ai_chat_bot.py  # Web UI
# OR
python3 multi_agent_service.py  # CLI
```

## 🎯 What This Project Demonstrates

- **Multi-Agent AI System** using LangGraph
- **Vector Search** with Azure Cosmos DB
- **RAG (Retrieval Augmented Generation)** for product queries
- **Persistent Chat Memory** using Cosmos DB checkpoints
- **Multi-tenant Architecture** with hierarchical partitioning

Perfect for showcasing:
- AI/ML engineering skills
- Cloud architecture (Azure)
- Multi-agent systems
- Vector databases and RAG
- Full-stack AI applications

