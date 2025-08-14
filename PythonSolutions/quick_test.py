#!/usr/bin/env python3
"""
Quick Test Script for Blind 75 Algorithms
Simple demonstration of the testing system
"""

from test_runner import TestRunner
from test_config import print_setup_status

def main():
    print("🚀 Blind 75 Testing System")
    print("=" * 40)
    
    # First, validate the setup
    print_setup_status()
    print()
    
    # Create test runner
    runner = TestRunner()
    
    # List available algorithms
    algorithms = runner.list_available_algorithms()
    print(f"📋 Found {len(algorithms)} algorithms with test cases")
    
    # Test a simple algorithm first
    print("\n🧪 Testing a simple algorithm (TwoSum)...")
    try:
        result = runner.run_algorithm_tests("TwoSum")
        if result.get("status") != "error":
            print("✅ TwoSum test completed successfully!")
        else:
            print(f"❌ TwoSum test failed: {result.get('message')}")
    except Exception as e:
        print(f"❌ Error testing TwoSum: {e}")
    
    print("\n💡 Usage Examples:")
    print("  python test_runner.py list                    # List all algorithms")
    print("  python test_runner.py TwoSum                  # Test specific algorithm")
    print("  python test_runner.py all                     # Test all algorithms")
    print("  python test_runner.py save                    # Test all and save results")
    print("  python test_config.py                         # Validate setup")

if __name__ == "__main__":
    main()
