#!/usr/bin/env python3
"""
Simple Test Runner for Individual LeetCode Problems
Usage: python simple_runner.py <problem_name>
Example: python simple_runner.py TwoSum
"""

import sys
import time
from pathlib import Path

def load_test_cases(problem_name: str) -> list:
    """Load test cases from the corresponding .testcases.txt file."""
    test_cases_file = f"{problem_name}.testcases.txt"
    
    if not Path(test_cases_file).exists():
        print(f"❌ Test cases file {test_cases_file} not found!")
        print("Create it with the following format:")
        print("INPUT: [arg1, arg2, ...]")
        print("OUTPUT: expected_result")
        return []
    
    test_cases = []
    current_case = {}
    
    try:
        with open(test_cases_file, 'r') as f:
            lines = f.readlines()
        
        for line in lines:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            
            if line.startswith('INPUT:'):
                if current_case:
                    test_cases.append(current_case)
                current_case = {'args': []}
                input_data = line[6:].strip()
                if input_data:
                    # Parse the input data - it should be a list of arguments
                    try:
                        args = eval(input_data)
                        if isinstance(args, list):
                            current_case['args'] = args
                        else:
                            current_case['args'] = [args]
                    except:
                        current_case['args'] = [input_data]
            elif line.startswith('OUTPUT:'):
                current_case['expected'] = eval(line[7:])
        
        # Add the last test case
        if current_case:
            test_cases.append(current_case)
            
    except Exception as e:
        print(f"❌ Error loading test cases: {e}")
        return []
    
    return test_cases

def run_tests(problem_name: str):
    """Run tests for a specific problem."""
    print(f"🧪 Testing {problem_name}")
    print("=" * 50)
    
    # Load test cases
    test_cases = load_test_cases(problem_name)
    if not test_cases:
        return
    
    print(f"📋 Loaded {len(test_cases)} test cases")
    print()
    
    # Import the solution
    try:
        # Use importlib.util for Python 3.5+, fallback for older versions
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location(problem_name, f"{problem_name}.py")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
        except AttributeError:
            # Fallback for older Python versions
            import imp
            module = imp.load_source(problem_name, f"{problem_name}.py")
        
        if not hasattr(module, 'Solution'):
            print("❌ No Solution class found!")
            return
        
        solution_class = module.Solution
        solution_instance = solution_class()
        
        # Find the method to call
        method_name = None
        common_methods = [
            'twoSum', 'climbStairs', 'maxProfit', 'isValid', 'levelOrder',
            'merge', 'reverseList', 'hasCycle', 'isValidBST', 'maxDepth',
            'invertTree', 'lowestCommonAncestor', 'numIslands', 'groupAnagrams',
            'containsDuplicate'
        ]
        
        for method in common_methods:
            if hasattr(solution_instance, method):
                method_name = method
                break
        
        if not method_name:
            methods = [method for method in dir(solution_instance) 
                      if not method.startswith('_') and callable(getattr(solution_instance, method))]
            method_name = methods[0] if methods else None
        
        if not method_name:
            print("❌ Could not determine method name!")
            return
        
        print(f"🔍 Using method: {method_name}")
        print()
        
        # Run tests
        passed = 0
        failed = 0
        total_time = 0
        
        for i, test_case in enumerate(test_cases):
            print(f"Test {i+1}: ", end="")
            
            try:
                start_time = time.time()
                method = getattr(solution_instance, method_name)
                result = method(*test_case['args'])
                execution_time = time.time() - start_time
                total_time += execution_time
                
                expected = test_case['expected']
                if result == expected:
                    print(f"✅ PASSED ({execution_time:.4f}s)")
                    print(f"   Input: {test_case['args']}")
                    print(f"   Output: {result}")
                    passed += 1
                else:
                    print(f"❌ FAILED ({execution_time:.4f}s)")
                    print(f"   Input: {test_case['args']}")
                    print(f"   Expected: {expected}")
                    print(f"   Got: {result}")
                    failed += 1
                
            except Exception as e:
                print(f"❌ ERROR: {e}")
                failed += 1
            
            print()
        
        # Print summary
        print("=" * 50)
        print(f"📊 RESULTS: {passed}/{passed + failed} tests passed")
        print(f"⏱️  Total time: {total_time:.4f}s")
        
        if failed == 0:
            print("🎉 All tests passed!")
        else:
            print(f"💥 {failed} test(s) failed")
            
    except Exception as e:
        print(f"❌ Error importing solution: {e}")

def main():
    """Main function."""
    if len(sys.argv) != 2:
        print("Usage: python simple_runner.py <problem_name>")
        print("Example: python simple_runner.py TwoSum")
        sys.exit(1)
    
    problem_name = sys.argv[1]
    
    if not Path(f"{problem_name}.py").exists():
        print(f"❌ Solution file {problem_name}.py not found!")
        sys.exit(1)
    
    run_tests(problem_name)

if __name__ == "__main__":
    main()
