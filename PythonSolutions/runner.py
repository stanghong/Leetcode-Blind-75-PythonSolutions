#!/usr/bin/env python3
"""
Offline LeetCode-style Test Runner
This script runs all solutions against their test cases and provides detailed feedback.
"""

import os
import sys
import time
from typing import Dict, List, Any, Tuple
from pathlib import Path

class TestRunner:
    def __init__(self, solutions_dir: str = "."):
        self.solutions_dir = Path(solutions_dir)
        self.results = {}
        
    def find_solution_files(self) -> List[Path]:
        """Find all Python solution files."""
        solution_files = []
        for file_path in self.solutions_dir.glob("*.py"):
            if file_path.name != "runner.py" and file_path.name != "simple_runner.py" and file_path.name != "__init__.py":
                solution_files.append(file_path)
        return sorted(solution_files)
    
    def run_single_test(self, solution_file: Path, test_cases: List[Dict]) -> Dict:
        """Run a single solution against its test cases."""
        try:
            # Import the solution module
            module_name = solution_file.stem
            try:
                import importlib.util
                spec = importlib.util.spec_from_file_location(module_name, str(solution_file))
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)
            except AttributeError:
                # Fallback for older Python versions
                import imp
                module = imp.load_source(module_name, str(solution_file))
            
            # Get the Solution class
            if not hasattr(module, 'Solution'):
                return {"error": f"No Solution class found in {module_name}"}
            
            solution_class = module.Solution
            solution_instance = solution_class()
            
            results = {
                "file": solution_file.name,
                "tests": [],
                "passed": 0,
                "failed": 0,
                "total_time": 0
            }
            
            for i, test_case in enumerate(test_cases):
                test_result = self._run_test_case(solution_instance, test_case, i)
                results["tests"].append(test_result)
                
                if test_result["passed"]:
                    results["passed"] += 1
                else:
                    results["failed"] += 1
                
                results["total_time"] += test_result["execution_time"]
            
            return results
            
        except Exception as e:
            return {"error": f"Error running {solution_file.name}: {str(e)}"}
    
    def _run_test_case(self, solution_instance: Any, test_case: Dict, test_num: int) -> Dict:
        """Run a single test case."""
        start_time = time.time()
        
        try:
            # Find the method to call
            method_name = test_case.get("method", None)
            if not method_name:
                # Try to guess the method name from the first test case
                method_name = self._guess_method_name(solution_instance)
            
            if not method_name:
                return {
                    "test_num": test_num,
                    "passed": False,
                    "error": "Could not determine method name",
                    "execution_time": 0
                }
            
            method = getattr(solution_instance, method_name)
            args = test_case.get("args", [])
            
            # Run the method
            result = method(*args)
            
            execution_time = time.time() - start_time
            
            # Check if result matches expected output
            expected = test_case.get("expected")
            passed = result == expected
            
            return {
                "test_num": test_num,
                "passed": passed,
                "input": args,
                "expected": expected,
                "actual": result,
                "execution_time": execution_time,
                "error": None
            }
            
        except Exception as e:
            execution_time = time.time() - start_time
            return {
                "test_num": test_num,
                "passed": False,
                "error": str(e),
                "execution_time": execution_time
            }
    
    def _guess_method_name(self, solution_instance: Any) -> str:
        """Try to guess the method name from the solution instance."""
        # Common LeetCode method names
        common_methods = [
            'twoSum', 'climbStairs', 'maxProfit', 'isValid', 'levelOrder',
            'merge', 'reverseList', 'hasCycle', 'isValidBST', 'maxDepth',
            'invertTree', 'lowestCommonAncestor', 'numIslands', 'groupAnagrams',
            'containsDuplicate'
        ]
        
        for method in common_methods:
            if hasattr(solution_instance, method):
                return method
        
        # If no common method found, return the first method that's not private
        methods = [method for method in dir(solution_instance) 
                  if not method.startswith('_') and callable(getattr(solution_instance, method))]
        return methods[0] if methods else None
    
    def run_all_tests(self) -> Dict:
        """Run all solutions against their test cases."""
        solution_files = self.find_solution_files()
        
        print(f"Found {len(solution_files)} solution files")
        print("=" * 60)
        
        for solution_file in solution_files:
            print(f"\nTesting: {solution_file.name}")
            
            # Look for test cases file
            test_cases_file = solution_file.with_suffix('.testcases.txt')
            if test_cases_file.exists():
                test_cases = self._load_test_cases(test_cases_file)
                result = self.run_single_test(solution_file, test_cases)
                self.results[solution_file.name] = result
                self._print_result(result)
            else:
                print(f"  ⚠️  No test cases found for {solution_file.name}")
                print(f"     Create {test_cases_file.name} to add test cases")
        
        return self.results
    
    def _load_test_cases(self, test_cases_file: Path) -> List[Dict]:
        """Load test cases from a text file."""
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
                elif line.startswith('METHOD:'):
                    current_case['method'] = line[7:]
            
            # Add the last test case
            if current_case:
                test_cases.append(current_case)
                
        except Exception as e:
            print(f"Error loading test cases from {test_cases_file}: {e}")
            return []
        
        return test_cases
    
    def _print_result(self, result: Dict):
        """Print the result of running tests for a solution."""
        if "error" in result:
            print(f"  ❌ Error: {result['error']}")
            return
        
        print(f"  📊 Results: {result['passed']}/{result['passed'] + result['failed']} tests passed")
        print(f"  ⏱️  Total time: {result['total_time']:.4f}s")
        
        if result['failed'] > 0:
            print("  ❌ Failed tests:")
            for test in result['tests']:
                if not test['passed']:
                    print(f"    Test {test['test_num']}: {test['error']}")
                    if 'input' in test and 'expected' in test and 'actual' in test:
                        print(f"      Input: {test['input']}")
                        print(f"      Expected: {test['expected']}")
                        print(f"      Got: {test['actual']}")
    
    def print_summary(self):
        """Print a summary of all test results."""
        if not self.results:
            print("No results to summarize")
            return
        
        print("\n" + "=" * 60)
        print("SUMMARY")
        print("=" * 60)
        
        total_passed = 0
        total_failed = 0
        total_files = len(self.results)
        successful_files = 0
        
        for filename, result in self.results.items():
            if "error" not in result:
                total_passed += result['passed']
                total_failed += result['failed']
                if result['failed'] == 0:
                    successful_files += 1
        
        print(f"Total files tested: {total_files}")
        print(f"Successful files: {successful_files}/{total_files}")
        print(f"Total tests passed: {total_passed}")
        print(f"Total tests failed: {total_failed}")
        
        if total_passed + total_failed > 0:
            success_rate = (total_passed / (total_passed + total_failed)) * 100
            print(f"Success rate: {success_rate:.1f}%")

def main():
    """Main function to run the test harness."""
    runner = TestRunner()
    
    try:
        runner.run_all_tests()
        runner.print_summary()
    except KeyboardInterrupt:
        print("\n\nTest run interrupted by user")
    except Exception as e:
        print(f"\nError during test run: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
