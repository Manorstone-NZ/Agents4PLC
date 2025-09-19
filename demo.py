#!/usr/bin/env python3
"""
Agents4PLC Demo Runner
A simple script to test and run the Agents4PLC system
"""

import sys
import os
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).resolve().parent
sys.path.append(str(project_root))

def test_environment():
    """Test if the environment is properly set up"""
    print("🔧 Testing Agents4PLC Environment...")
    
    # Test Python environment
    print(f"✓ Python version: {sys.version}")
    
    # Test imports
    try:
        import langchain
        print(f"✓ LangChain version: {langchain.__version__}")
    except ImportError as e:
        print(f"✗ LangChain import failed: {e}")
        return False
    
    try:
        from config import chat_model, api_key
        print(f"✓ Config loaded - Model: {chat_model}")
        if api_key == "your-openai-api-key-here":
            print("⚠️  Warning: API key not configured yet")
        else:
            print("✓ API key configured")
    except ImportError as e:
        print(f"✗ Config import failed: {e}")
        return False
    
    # Test tool availability
    tools = {
        "PLC Compiler (plc)": "plc --version",
        "nuXmv": "nuxmv -help | head -1",
        "CBMC": "cbmc --version | head -1"
    }
    
    for tool_name, command in tools.items():
        try:
            result = os.system(f"{command} > /dev/null 2>&1")
            if result == 0:
                print(f"✓ {tool_name} available")
            else:
                print(f"⚠️  {tool_name} not found")
        except:
            print(f"✗ {tool_name} test failed")
    
    return True

def show_benchmarks():
    """Show available benchmark cases"""
    print("\n📊 Available Benchmark Cases:")
    
    benchmark_dirs = ["benchmark_v1", "benchmark_v2"]
    total_cases = 0
    
    for benchmark_dir in benchmark_dirs:
        if os.path.exists(benchmark_dir):
            print(f"\n  {benchmark_dir}/")
            for file in os.listdir(benchmark_dir):
                if file.endswith('.jsonl'):
                    file_path = os.path.join(benchmark_dir, file)
                    try:
                        with open(file_path, 'r') as f:
                            lines = f.readlines()
                            count = len(lines)
                            total_cases += count
                            print(f"    {file}: {count} cases")
                    except:
                        print(f"    {file}: (unable to count)")
    
    print(f"\n  Total: {total_cases} test cases available")

def run_simple_test():
    """Run a simple test without API calls"""
    print("\n🧪 Running Simple Test (No API Required)...")
    
    try:
        # Test loading a benchmark case
        import json
        with open("benchmark_v1/easy.jsonl", 'r') as f:
            first_case = json.loads(f.readline())
        
        print(f"✓ Loaded test case: {first_case['id']}")
        print(f"  Instruction preview: {first_case['instruction'][:100]}...")
        
        # Test verification tools
        from src.tools import *
        print("✓ Tools module loaded successfully")
        
        # Test compiler (without actually compiling)
        print("✓ System components ready")
        
        return True
        
    except Exception as e:
        print(f"✗ Simple test failed: {e}")
        return False

def configure_api_key():
    """Interactive API key configuration"""
    print("\n🔑 API Key Configuration")
    print("To use the multi-agent system, you need to configure an API key.")
    print("Supported providers:")
    print("  1. OpenAI (GPT-3.5, GPT-4)")
    print("  2. DeepSeek")
    print("  3. Other OpenAI-compatible endpoints")
    
    choice = input("\nDo you want to configure an API key now? (y/n): ").strip().lower()
    
    if choice == 'y':
        api_key = input("Enter your API key: ").strip()
        if api_key:
            # Update config.py
            with open("config.py", 'r') as f:
                content = f.read()
            
            content = content.replace(
                'openai_api_key = "your-openai-api-key-here"',
                f'openai_api_key = "{api_key}"'
            )
            
            with open("config.py", 'w') as f:
                f.write(content)
            
            print("✓ API key configured successfully!")
            return True
    
    print("⚠️  Skipping API configuration. Some features will not work.")
    return False

def run_benchmark_case():
    """Run a single benchmark case"""
    print("\n🚀 Running Benchmark Case...")
    
    try:
        # Check if API key is configured
        from config import openai_api_key
        if openai_api_key == "your-openai-api-key-here":
            print("❌ API key not configured. Please run the setup first.")
            return False
        
        # Load a simple case
        import json
        with open("benchmark_v1/easy.jsonl", 'r') as f:
            test_case = json.loads(f.readline())
        
        print(f"Running test case: {test_case['id']}")
        
        # Import and run the batch framework
        from src.batch_run_framework import batch_run_json_dataset
        
        # Run on single case
        results = batch_run_json_dataset([test_case])
        
        print("✓ Test case completed!")
        print(f"Results: {len(results)} outputs generated")
        
        return True
        
    except Exception as e:
        print(f"❌ Benchmark run failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Main demo runner"""
    print("=" * 50)
    print("🤖 AGENTS4PLC DEMO RUNNER")
    print("=" * 50)
    
    # Test environment
    if not test_environment():
        print("\n❌ Environment test failed. Please check your setup.")
        return
    
    # Show benchmarks
    show_benchmarks()
    
    while True:
        print("\n" + "=" * 30)
        print("Choose an option:")
        print("1. Run simple test (no API key needed)")
        print("2. Configure API key")
        print("3. Run benchmark case (requires API key)")
        print("4. Show system info")
        print("5. Exit")
        
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            run_simple_test()
        elif choice == "2":
            configure_api_key()
        elif choice == "3":
            run_benchmark_case()
        elif choice == "4":
            test_environment()
            show_benchmarks()
        elif choice == "5":
            print("\n👋 Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()