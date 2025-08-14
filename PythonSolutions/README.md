# Offline LeetCode-Style Environment

This directory contains a complete offline LeetCode-style environment that allows you to practice coding problems locally with automated testing.

## 🏗️ Structure

```
PythonSolutions/
├── runner.py              # Main test runner for all problems
├── simple_runner.py       # Simple runner for individual problems
├── README.md              # This file
├── TwoSum.py              # Solution file
├── TwoSum.testcases.txt   # Test cases for TwoSum
├── ClimbingStairs.py      # Solution file
├── ClimbingStairs.testcases.txt # Test cases for ClimbingStairs
├── BestTimetoBuyandSellStock.py # Solution file
├── BestTimetoBuyandSellStock.testcases.txt # Test cases
└── ...                    # More problems and test cases
```

## 🚀 Quick Start

### 1. Test a Single Problem

```bash
# Test TwoSum
python simple_runner.py TwoSum

# Test ClimbingStairs
python simple_runner.py ClimbingStairs

# Test BestTimetoBuyandSellStock
python simple_runner.py BestTimetoBuyandSellStock
```

### 2. Test All Problems

```bash
# Run all tests
python runner.py
```

## 📝 Test Case Format

Test cases are stored in `.testcases.txt` files with the following format:

```
# Comment line (optional)
INPUT: [arg1, arg2, ...]
OUTPUT: expected_result

# Another test case
INPUT: [different_args]
OUTPUT: different_expected_result
```

### Example: TwoSum.testcases.txt

```
# Two Sum Test Cases
INPUT: [2, 7, 11, 15]
INPUT: 9
OUTPUT: [0, 1]

INPUT: [3, 2, 4]
INPUT: 6
OUTPUT: [1, 2]
```

## 🧪 How It Works

### Simple Runner (`simple_runner.py`)
- Tests a single problem
- Shows detailed results for each test case
- Displays execution time
- Provides clear pass/fail feedback

### Main Runner (`runner.py`)
- Tests all problems in the directory
- Generates comprehensive reports
- Shows overall statistics
- Handles errors gracefully

## 🔧 Adding New Problems

### 1. Create the Solution File

Create a Python file (e.g., `NewProblem.py`) with this structure:

```python
from typing import List

class Solution:
    def solveProblem(self, arg1: int, arg2: List[int]) -> int:
        # Your solution here
        return result
```

### 2. Create Test Cases

Create a corresponding `.testcases.txt` file:

```
# Test case 1
INPUT: 5
INPUT: [1, 2, 3, 4, 5]
OUTPUT: 15

# Test case 2
INPUT: 3
INPUT: [10, 20, 30]
OUTPUT: 60
```

### 3. Test Your Solution

```bash
python simple_runner.py NewProblem
```

## 📊 Test Results

The test runners provide:

- ✅ **Pass/Fail Status**: Clear indication of test results
- ⏱️ **Execution Time**: Performance metrics for each test
- 📋 **Input/Output**: Shows what was tested and expected
- 🎯 **Error Details**: Clear error messages for failed tests
- 📈 **Summary Statistics**: Overall performance overview

## 🛠️ Troubleshooting

### Common Issues

1. **"No Solution class found"**
   - Ensure your Python file has a `Solution` class
   - Check that the class name is exactly `Solution`

2. **"Could not determine method name"**
   - The runner tries to guess the method name
   - Add a `METHOD:` line in your test cases if needed

3. **Import errors**
   - Make sure all required imports are at the top of your solution file
   - Check for syntax errors in your Python code

### Debug Mode

For debugging, you can modify the test runners to add more verbose output or break on specific test cases.

## 🎯 Best Practices

### Writing Solutions
- Use descriptive variable names
- Add type hints for clarity
- Handle edge cases properly
- Keep solutions readable and maintainable

### Writing Test Cases
- Include edge cases (empty arrays, single elements, etc.)
- Test boundary conditions
- Use realistic input sizes
- Cover different scenarios

### Performance
- The test runner measures execution time
- Use this to optimize your solutions
- Consider time complexity in your approach

## 🔄 Continuous Improvement

- Add more test cases as you discover edge cases
- Refactor solutions for better performance
- Share test cases with others
- Contribute to the test suite

## 📚 Example Workflow

1. **Choose a problem** from the Blind 75 list
2. **Implement your solution** in a new Python file
3. **Create comprehensive test cases** in a `.testcases.txt` file
4. **Test your solution** using `simple_runner.py`
5. **Debug and optimize** until all tests pass
6. **Run all tests** to ensure no regressions
7. **Move to the next problem**

## 🎉 Benefits

- **Practice offline** without internet dependency
- **Immediate feedback** on your solutions
- **Performance tracking** with execution times
- **Comprehensive testing** with multiple test cases
- **Professional development** workflow
- **Portfolio building** with tested solutions

Happy coding! 🚀
