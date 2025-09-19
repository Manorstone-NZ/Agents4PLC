#!/usr/bin/env python3
"""
Agents4PLC Demo Runner
Quick test and demo of the PLC code generation system
"""

import sys
import json
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).resolve().parent
sys.path.append(str(project_root))

def test_api_connection():
    """Test if the API key works"""
    print("🔑 Testing API connection...")
    
    try:
        from src.simple_call_llm import call_llm
        
        # Simple test call
        response = call_llm(
            "You are a helpful assistant.", 
            "Say 'Hello' if you can respond."
        )
        
        if response and len(response.strip()) > 0:
            print(f"✓ API connection successful!")
            print(f"  Response: {response.strip()[:50]}...")
            return True
        else:
            print("✗ API returned empty response")
            return False
            
    except Exception as e:
        print(f"✗ API test failed: {e}")
        return False

def run_simple_plc_generation():
    """Run a simple PLC code generation example"""
    print("\n🤖 Running Simple PLC Code Generation...")
    
    try:
        from src.simple_call_llm import call_llm
        
        # Load a simple test case
        with open("benchmark_v1/easy.jsonl", 'r') as f:
            test_case = json.loads(f.readline())
        
        print(f"Test case: {test_case['id']}")
        print(f"Task: {test_case['instruction'][:100]}...")
        
        # Generate PLC code using simple LLM call
        sys_msg = """You are an expert PLC programmer. Generate Structured Text (ST) code for industrial control systems following IEC-61131-3 standards. Provide only the code without explanations."""
        
        user_msg = test_case['instruction']
        
        print("\n🔄 Generating PLC code...")
        response = call_llm(sys_msg, user_msg)
        
        print("\n📝 Generated PLC Code:")
        print("-" * 40)
        print(response)
        print("-" * 40)
        
        return True
        
    except Exception as e:
        print(f"✗ PLC generation failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def run_multi_agent_example():
    """Run a multi-agent workflow example"""
    print("\n🔗 Running Multi-Agent Workflow...")
    
    try:
        # Load a test case
        with open("benchmark_v1/easy.jsonl", 'r') as f:
            test_case = json.loads(f.readline())
        
        print(f"Running multi-agent workflow for: {test_case['id']}")
        
        # Run the batch framework on a single case
        from src.batch_run_framework import batch_run_json_dataset
        
        results = batch_run_json_dataset([test_case])
        
        print("✓ Multi-agent workflow completed!")
        if results:
            print(f"  Generated {len(results)} results")
            print(f"  Check the 'result/' directory for detailed outputs")
        
        return True
        
    except Exception as e:
        print(f"✗ Multi-agent workflow failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main demo function"""
    print("=" * 50)
    print("🤖 AGENTS4PLC - Ready to Run!")
    print("=" * 50)
    
    # Test API connection first
    if not test_api_connection():
        print("\n❌ API connection failed. Please check your API key.")
        return
    
    print("\nChoose a demo:")
    print("1. Simple PLC Code Generation")
    print("2. Full Multi-Agent Workflow") 
    print("3. Both")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == "1":
        run_simple_plc_generation()
    elif choice == "2":
        run_multi_agent_example()
    elif choice == "3":
        run_simple_plc_generation()
        print("\n" + "="*30)
        run_multi_agent_example()
    else:
        print("Invalid choice. Running simple generation...")
        run_simple_plc_generation()
    
    print("\n🎉 Demo completed!")
    print("Check the generated files and results in the project directories.")

if __name__ == "__main__":
    main()