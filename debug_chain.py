#!/usr/bin/env python3
"""
Debug script to test the autonomous chain step by step
"""

import time
from app.celery_app import celery

def test_chain_step_by_step():
    """Test each step of the chain individually"""
    
    print("🔍 DEBUGGING AUTONOMOUS CHAIN STEP BY STEP")
    print("=" * 50)
    
    # Step 1: Test Reddit Fetcher Chain
    print("\n[1] 🧪 Testing Reddit Fetcher Chain...")
    try:
        from app.agents.reddit_fetcher_chain import fetch_reddit_posts_and_trigger
        print("   ✅ Reddit Fetcher Chain imported successfully")
        
        # Test the task registration
        task_name = "app.agents.reddit_fetcher_chain.fetch_reddit_posts_and_trigger"
        if task_name in celery.tasks:
            print(f"   ✅ Task registered: {task_name}")
        else:
            print(f"   ❌ Task NOT registered: {task_name}")
            print(f"   Available tasks: {list(celery.tasks.keys())}")
            
    except Exception as e:
        print(f"   ❌ Error importing Reddit Fetcher Chain: {e}")
    
    # Step 2: Test MarketAux Fetcher Chain
    print("\n[2] 🧪 Testing MarketAux Fetcher Chain...")
    try:
        from app.agents.marketaux_fetcher_chain import fetch_marketaux_news_and_trigger
        print("   ✅ MarketAux Fetcher Chain imported successfully")
        
        # Test the task registration
        task_name = "app.agents.marketaux_fetcher_chain.fetch_marketaux_news_and_trigger"
        if task_name in celery.tasks:
            print(f"   ✅ Task registered: {task_name}")
        else:
            print(f"   ❌ Task NOT registered: {task_name}")
            
    except Exception as e:
        print(f"   ❌ Error importing MarketAux Fetcher Chain: {e}")
    
    # Step 3: Test Price Fetcher Chain
    print("\n[3] 🧪 Testing Price Fetcher Chain...")
    try:
        from app.agents.price_fetcher_chain import fetch_price_data_and_trigger
        print("   ✅ Price Fetcher Chain imported successfully")
        
        # Test the task registration
        task_name = "app.agents.price_fetcher_chain.fetch_price_data_and_trigger"
        if task_name in celery.tasks:
            print(f"   ✅ Task registered: {task_name}")
        else:
            print(f"   ❌ Task NOT registered: {task_name}")
            
    except Exception as e:
        print(f"   ❌ Error importing Price Fetcher Chain: {e}")
    
    # Step 4: Test Task Execution
    print("\n[4] 🧪 Testing Task Execution...")
    try:
        print("   🔗 Testing Reddit Fetcher Chain execution...")
        reddit_task = fetch_reddit_posts_and_trigger.delay("TSLA", 5)
        print(f"   ✅ Reddit task created: {reddit_task.id}")
        
        # Wait a bit for the task to execute
        print("   ⏳ Waiting for task execution...")
        time.sleep(3)
        
        # Check if the task completed
        if reddit_task.ready():
            result = reddit_task.get()
            print(f"   ✅ Reddit task completed: {result}")
        else:
            print("   ⏳ Reddit task still running...")
            
    except Exception as e:
        print(f"   ❌ Error executing Reddit task: {e}")
    
    print("\n🔍 DEBUG COMPLETE")

if __name__ == "__main__":
    test_chain_step_by_step() 