#!/usr/bin/env python3
"""
Enhanced Test Runner for Blind 75 Algorithms
Organized test cases in separate folder with improved functionality
"""

import os
import sys
import time
import json
from pathlib import Path
from typing import Dict, List, Any, Tuple

class TestRunner:
    def __init__(self):
        self.test_cases_dir = Path("test_cases")
        self.algorithms_dir = Path(".")
        self.results = {}
        
    def load_test_cases(self, algorithm_name: str) -> List[Dict[str, Any]]:
        """Load test cases for a specific algorithm"""
        test_file = self.test_cases_dir / f"{algorithm_name}.testcases.txt"
        
        if not test_file.exists():
            print(f"❌ Test cases file not found: {test_file}")
            return []
            
        test_cases = []
        current_case = {}
        
        with open(test_file, 'r') as f:
            for line in f:
                line = line.strip()
                if line.startswith('#') or not line:
                    continue
                    
                if line.startswith('INPUT:'):
                    # Parse input from the format: INPUT: [params]
                    input_str = line.split('INPUT:', 1)[1].strip()
                    try:
                        # Parse the input string
                        current_case['input'] = eval(input_str)
                    except Exception as e:
                        print(f"⚠️  Warning: Could not parse input '{input_str}': {e}")
                        current_case['input'] = input_str
                        
                elif line.startswith('OUTPUT:'):
                    # Parse expected output
                    output_str = line.split('OUTPUT:', 1)[1].strip()
                    try:
                        current_case['expected'] = eval(output_str)
                    except Exception as e:
                        print(f"⚠️  Warning: Could not parse output '{output_str}': {e}")
                        current_case['expected'] = output_str
                        
                    if current_case:
                        test_cases.append(current_case.copy())
                        current_case = {}
                        
        return test_cases
    
    def find_algorithm_file(self, algorithm_name: str) -> str:
        """Find the Python file for the algorithm"""
        # Common variations of algorithm names
        variations = [
            algorithm_name,
            algorithm_name.replace('_', ''),
            algorithm_name.replace('_', '').replace('(', '').replace(')', ''),
            algorithm_name.replace('(', '').replace(')', ''),
            algorithm_name.replace('_', '').replace('(', '').replace(')', '').replace('Of', ''),
            algorithm_name.replace('_', '').replace('(', '').replace(')', '').replace('Of', '').replace('A', ''),
        ]
        
        for var in variations:
            # Look for exact match first
            exact_file = f"{var}.py"
            if os.path.exists(exact_file):
                return exact_file
                
            # Look for files containing the name
            for file in os.listdir('.'):
                if file.endswith('.py') and var.lower() in file.lower():
                    return file
                    
        return None
    
    def run_single_test(self, algorithm_name: str, test_case: Dict[str, Any]) -> Tuple[bool, Any, str]:
        """Run a single test case"""
        try:
            # Import the algorithm module using exec
            algorithm_file = self.find_algorithm_file(algorithm_name)
            if not algorithm_file:
                return False, None, f"Algorithm file not found for {algorithm_name}"
                
            # Read and execute the file
            with open(algorithm_file, 'r') as f:
                code = f.read()
                
            # Create a new namespace
            namespace = {}
            exec(code, namespace)
            
            # Find the Solution class
            if 'Solution' not in namespace:
                return False, None, "Solution class not found"
                
            solution_class = namespace['Solution']
            solution = solution_class()
            
            # Find the main method (usually the first method that's not __init__)
            methods = [m for m in dir(solution) if not m.startswith('_') and callable(getattr(solution, m))]
            if not methods:
                return False, None, "No methods found in Solution class"
                
            # Use the first method (usually the main one)
            method_name = methods[0]
            method = getattr(solution, method_name)
            
            # Prepare input - handle the nested list format
            input_data = test_case['input']
            
            # If input is a list with one element that's also a list, unwrap it
            if isinstance(input_data, list) and len(input_data) == 1 and isinstance(input_data[0], list):
                input_data = input_data[0]
            elif isinstance(input_data, list) and len(input_data) == 1:
                input_data = input_data[0]
                
            # Run the method
            start_time = time.time()
            if isinstance(input_data, (list, tuple)):
                result = method(*input_data)
            else:
                result = method(input_data)
            execution_time = time.time() - start_time
            
            # Check if result matches expected output
            expected = test_case['expected']
            passed = result == expected
            
            return passed, result, f"Execution time: {execution_time:.4f}s"
            
        except Exception as e:
            return False, None, f"Error: {str(e)}"
    
    def run_algorithm_tests(self, algorithm_name: str) -> Dict[str, Any]:
        """Run all test cases for a specific algorithm"""
        print(f"\n🧪 Testing {algorithm_name}...")
        print("=" * 50)
        
        test_cases = self.load_test_cases(algorithm_name)
        if not test_cases:
            return {"status": "error", "message": "No test cases found"}
            
        results = {
            "algorithm": algorithm_name,
            "total_tests": len(test_cases),
            "passed": 0,
            "failed": 0,
            "errors": 0,
            "test_results": [],
            "execution_time": 0
        }
        
        start_time = time.time()
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"Test {i}/{len(test_cases)}: ", end="")
            
            passed, result, message = self.run_single_test(algorithm_name, test_case)
            
            if passed:
                print("✅ PASSED")
                results["passed"] += 1
                status = "PASSED"
            elif result is None:
                print("❌ ERROR")
                results["errors"] += 1
                status = "ERROR"
            else:
                print("❌ FAILED")
                results["failed"] += 1
                status = "FAILED"
                
            test_result = {
                "test_number": i,
                "input": test_case["input"],
                "expected": test_case["expected"],
                "actual": result,
                "status": status,
                "message": message
            }
            results["test_results"].append(test_result)
            
        results["execution_time"] = time.time() - start_time
        
        # Print summary
        print(f"\n📊 Summary for {algorithm_name}:")
        print(f"   Total Tests: {results['total_tests']}")
        print(f"   ✅ Passed: {results['passed']}")
        print(f"   ❌ Failed: {results['failed']}")
        print(f"   ⚠️  Errors: {results['errors']}")
        print(f"   ⏱️  Total Time: {results['execution_time']:.4f}s")
        
        return results
    
    def list_available_algorithms(self) -> List[str]:
        """List all available algorithms with test cases"""
        algorithms = []
        for test_file in self.test_cases_dir.glob("*.testcases.txt"):
            algorithm_name = test_file.stem.replace('.testcases', '')
            algorithms.append(algorithm_name)
        return sorted(algorithms)
    
    def run_all_tests(self) -> Dict[str, Any]:
        """Run tests for all available algorithms"""
        algorithms = self.list_available_algorithms()
        
        print(f"🚀 Running tests for {len(algorithms)} algorithms...")
        print("=" * 60)
        
        all_results = {
            "total_algorithms": len(algorithms),
            "total_tests": 0,
            "total_passed": 0,
            "total_failed": 0,
            "total_errors": 0,
            "algorithm_results": {},
            "start_time": time.time()
        }
        
        for algorithm in algorithms:
            result = self.run_algorithm_tests(algorithm)
            all_results["algorithm_results"][algorithm] = result
            
            if result.get("status") != "error":
                all_results["total_tests"] += result["total_tests"]
                all_results["total_passed"] += result["passed"]
                all_results["total_failed"] += result["failed"]
                all_results["total_errors"] += result["errors"]
        
        all_results["total_time"] = time.time() - all_results["start_time"]
        
        # Print final summary
        print("\n" + "=" * 60)
        print("🏆 FINAL SUMMARY")
        print("=" * 60)
        print(f"📊 Total Algorithms Tested: {all_results['total_algorithms']}")
        print(f"🧪 Total Tests: {all_results['total_tests']}")
        print(f"✅ Total Passed: {all_results['total_passed']}")
        print(f"❌ Total Failed: {all_results['total_failed']}")
        print(f"⚠️  Total Errors: {all_results['total_errors']}")
        print(f"⏱️  Total Execution Time: {all_results['total_time']:.4f}s")
        
        if all_results['total_tests'] > 0:
            success_rate = (all_results['total_passed'] / all_results['total_tests']) * 100
            print(f"📈 Success Rate: {success_rate:.1f}%")
        
        return all_results
    
    def save_results(self, results: Dict[str, Any], filename: str = "test_results.json"):
        """Save test results to JSON file"""
        with open(filename, 'w') as f:
            json.dump(results, f, indent=2, default=str)
        print(f"\n💾 Results saved to {filename}")

def main():
    runner = TestRunner()
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python test_runner.py all                    # Run all tests")
        print("  python test_runner.py list                   # List available algorithms")
        print("  python test_runner.py <algorithm_name>       # Test specific algorithm")
        print("  python test_runner.py save                   # Run all tests and save results")
        return
    
    command = sys.argv[1].lower()
    
    if command == "list":
        algorithms = runner.list_available_algorithms()
        print("📋 Available Algorithms:")
        for i, alg in enumerate(algorithms, 1):
            print(f"  {i:2d}. {alg}")
        print(f"\nTotal: {len(algorithms)} algorithms")
        
    elif command == "all":
        runner.run_all_tests()
        
    elif command == "save":
        results = runner.run_all_tests()
        runner.save_results(results)
        
    else:
        # Test specific algorithm
        algorithm_name = sys.argv[1]
        if not os.path.exists(runner.test_cases_dir / f"{algorithm_name}.testcases.txt"):
            print(f"❌ No test cases found for {algorithm_name}")
            print("Use 'python test_runner.py list' to see available algorithms")
            return
            
        result = runner.run_algorithm_tests(algorithm_name)
        if result.get("status") == "error":
            print(f"❌ Error: {result['message']}")

if __name__ == "__main__":
    main()
