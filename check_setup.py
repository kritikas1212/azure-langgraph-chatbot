#!/usr/bin/env python3
"""
Setup verification script for Multi-Agent LangGraph project.
This script checks if all required environment variables are set.
"""

import os
import sys

def check_environment_variables():
    """Check if all required environment variables are set."""
    required_vars = [
        "COSMOSDB_ENDPOINT",
        "COSMOSDB_KEY",
        "AZURE_OPENAI_API_KEY",
        "AZURE_OPENAI_ENDPOINT",
        "AZURE_OPENAI_EMBEDDINGDEPLOYMENTID"
    ]
    
    missing_vars = []
    present_vars = []
    
    print("Checking environment variables...")
    print("-" * 50)
    
    for var in required_vars:
        value = os.getenv(var)
        if value:
            # Mask the value for security
            masked_value = value[:10] + "..." if len(value) > 10 else "***"
            print(f"✓ {var}: {masked_value}")
            present_vars.append(var)
        else:
            print(f"✗ {var}: NOT SET")
            missing_vars.append(var)
    
    print("-" * 50)
    
    if missing_vars:
        print(f"\n❌ Missing {len(missing_vars)} environment variable(s):")
        for var in missing_vars:
            print(f"   - {var}")
        print("\nPlease set these environment variables before running the application.")
        print("You can export them in your shell or create a .env file.")
        print("\nExample:")
        print(f"export {missing_vars[0]}=\"your_value_here\"")
        return False
    else:
        print(f"\n✅ All {len(required_vars)} required environment variables are set!")
        return True

def check_dependencies():
    """Check if required Python packages are installed."""
    required_packages = [
        "azure.cosmos",
        "gradio",
        "langchain",
        "langgraph",
        "langgraph_checkpoint_cosmosdb",
        "openai"
    ]
    
    missing_packages = []
    
    print("\nChecking Python dependencies...")
    print("-" * 50)
    
    for package in required_packages:
        try:
            # Handle package name differences
            import_name = package.replace("-", "_")
            if package == "azure.cosmos":
                import_name = "azure.cosmos"
            elif package == "langgraph_checkpoint_cosmosdb":
                import_name = "langgraph_checkpoint_cosmosdb"
            
            __import__(import_name)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package}: NOT INSTALLED")
            missing_packages.append(package)
    
    print("-" * 50)
    
    if missing_packages:
        print(f"\n❌ Missing {len(missing_packages)} package(s):")
        for pkg in missing_packages:
            print(f"   - {pkg}")
        print("\nPlease install dependencies:")
        print("pip3 install -r src/app/requirements.txt")
        return False
    else:
        print(f"\n✅ All {len(required_packages)} required packages are installed!")
        return True

def main():
    """Main function to run all checks."""
    print("=" * 50)
    print("Multi-Agent LangGraph Setup Verification")
    print("=" * 50)
    
    env_ok = check_environment_variables()
    deps_ok = check_dependencies()
    
    print("\n" + "=" * 50)
    if env_ok and deps_ok:
        print("✅ Setup is complete! You can now run the application.")
        print("\nNext steps:")
        print("1. Initialize Cosmos DB: python3 src/app/azure_cosmos_db.py")
        print("2. Run chatbot UI: python3 src/app/ai_chat_bot.py")
        print("   OR")
        print("3. Run CLI mode: python3 src/app/multi_agent_service.py")
        return 0
    else:
        print("❌ Setup is incomplete. Please fix the issues above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())

