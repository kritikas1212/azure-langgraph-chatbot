# Setup Guide for Multi-Agent LangGraph Project

This guide will help you get the Multi-Agent AI Chatbot up and running.

## Prerequisites

Before you begin, ensure you have:

1. **Azure Cosmos DB account** with vector search enabled
   - Create an account at: https://learn.microsoft.com/azure/cosmos-db/create-cosmosdb-resources-portal
   - Enable vector search feature (wait at least 10 minutes after enabling before running the code)

2. **Azure OpenAI API key and endpoint**
   - Get your API key from: https://learn.microsoft.com/azure/ai-services/openai/overview

3. **Azure OpenAI Embedding Deployment ID**
   - Create an embedding deployment in your Azure OpenAI resource

4. **Python 3.10 or higher** installed on your system

## Installation Steps

### 1. Install Dependencies

Dependencies are already installed. If you need to reinstall:

```bash
cd multi-agent-langgraph
pip3 install -r src/app/requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root (or export them in your shell):

```bash
# Copy the example file
cp .env.example .env

# Edit .env with your actual credentials
# Or export them directly:
export COSMOSDB_ENDPOINT="your_cosmosdb_account_uri"
export COSMOSDB_KEY="your_cosmosdb_account_key"
export AZURE_OPENAI_API_KEY="your_azure_openai_api_key"
export AZURE_OPENAI_ENDPOINT="your_azure_openai_endpoint"
export AZURE_OPENAI_EMBEDDINGDEPLOYMENTID="your_azure_openai_embeddingdeploymentid"
```

**Note:** The application reads environment variables directly, so make sure they're set before running the scripts.

### 3. Initialize Cosmos DB Database

Run the setup script to create containers and load sample data:

```bash
cd src/app
python3 azure_cosmos_db.py
```

This will:
- Create the required Cosmos DB containers (Products, Users, PurchaseHistory, UserData, Chat)
- Load sample product data with vector embeddings
- Load sample user and purchase history data

**Important Notes:**
- The Products container is created with 10000 RUs for faster loading. If using a free tier, you may need to reduce this.
- Wait at least 10 minutes after enabling vector search in Cosmos DB before running this script.
- The script will generate embeddings for products, which may take some time.

### 4. Run the Application

#### Option A: Web UI (Gradio Chatbot)

Run the Gradio-based chatbot interface:

```bash
cd src/app
python3 ai_chat_bot.py
```

This will start a web server. Click on the URL provided in the output (usually `http://127.0.0.1:7860`) to access the chatbot.

#### Option B: CLI Interactive Mode

Run the interactive CLI to see agent handoffs:

```bash
cd src/app
python3 multi_agent_service.py
```

## Project Structure

```
multi-agent-langgraph/
├── src/app/
│   ├── ai_chat_bot.py          # Gradio web UI
│   ├── multi_agent_service.py  # Main multi-agent service
│   ├── azure_cosmos_db.py      # Database setup and operations
│   ├── azure_open_ai.py        # Azure OpenAI client configuration
│   ├── requirements.txt        # Python dependencies
│   └── data/                   # Sample data files
│       ├── final_products.json
│       ├── purchase_history.json
│       └── users.json
├── .env.example                # Environment variables template
└── README.md                   # Original project README
```

## Features

- **Multi-agent Architecture**: Uses LangGraph to orchestrate interactions between:
  - Triage Agent: Routes requests to appropriate agents
  - Product Agent: Answers product queries using RAG
  - Refund Agent: Handles refund requests
  - Sales Agent: Processes purchase orders

- **Vector Search**: Uses Azure Cosmos DB's native vector search with DiskANN index

- **Persistent Memory**: Chat memory and agent state stored in Cosmos DB

- **Multi-tenant Support**: Uses hierarchical partitioning for session management

## Troubleshooting

1. **Import Errors**: Make sure you're running scripts from the `src/app/` directory or adjust Python path
2. **Cosmos DB Connection**: Verify your endpoint and key are correct
3. **Vector Search**: Ensure vector search is enabled and you've waited 10+ minutes after enabling
4. **Rate Limiting**: The setup script includes retry logic for rate limits

## Next Steps

- Customize the agents' behavior in `multi_agent_service.py`
- Modify the UI in `ai_chat_bot.py`
- Add your own product data to `data/final_products.json`

