# 🧪 Blind 75 Testing System

## 📁 **New Organized Structure**

The test cases have been moved to a dedicated `test_cases/` folder for better organization:

```
PythonSolutions/
├── test_cases/                    # 📁 All test case files
│   ├── TwoSum.testcases.txt
│   ├── ValidParentheses.testcases.txt
│   ├── ValidAnagram.testcases.txt
│   └── ... (49 test case files)
├── test_runner.py                 # 🚀 Main testing script
├── test_config.py                 # ⚙️  Configuration and utilities
├── quick_test.py                  # 🧪 Quick test demonstration
├── TwoSum.py                      # 💻 Algorithm implementations
├── ValidParentheses.py
└── ... (algorithm files)
```

## 🚀 **Quick Start**

### **1. Validate Setup**
```bash
python test_config.py
```
This will check if all files are present and ready for testing.

### **2. List Available Algorithms**
```bash
python test_runner.py list
```
Shows all 49 algorithms with test cases.

### **3. Test a Specific Algorithm**
```bash
python test_runner.py TwoSum
python test_runner.py ValidParentheses
python test_runner.py MaximumSubarray
```

### **4. Test All Algorithms**
```bash
python test_runner.py all
```

### **5. Test and Save Results**
```bash
python test_runner.py save
```
Runs all tests and saves results to `test_results.json`.

## 🧪 **Testing Features**

### **Comprehensive Test Coverage**
- ✅ **49 algorithms** with test cases
- ✅ **12-18 test cases** per algorithm
- ✅ **Edge cases** and boundary conditions
- ✅ **Large input scenarios**
- ✅ **Performance timing**

### **Smart Algorithm Detection**
- Automatically finds algorithm files
- Handles naming variations
- Supports different file structures
- Error handling and reporting

### **Detailed Results**
- Individual test case results
- Pass/fail/error status
- Execution time per test
- Input/output comparison
- JSON export capability

## 📊 **Test Case Format**

Each test case file follows a standardized format:

```
# Algorithm Name Test Cases
# Format: INPUT: [parameters], OUTPUT: expected_result

# Test Case 1: Basic case
INPUT: [actual_input]
OUTPUT: expected_output

# Test Case 2: Edge case
INPUT: [edge_case_input]
OUTPUT: expected_output
```

## 🔧 **Advanced Usage**

### **Custom Test Execution**
```python
from test_runner import TestRunner

runner = TestRunner()

# Test specific algorithm
result = runner.run_algorithm_tests("TwoSum")

# Run all tests
all_results = runner.run_all_tests()

# Save results
runner.save_results(all_results, "my_results.json")
```

### **Configuration Management**
```python
from test_config import ALGORITHM_MAPPING, validate_setup

# Check setup
validation = validate_setup()

# Get algorithm file
file_path = ALGORITHM_MAPPING.get("TwoSum")
```

## 📈 **Performance Features**

### **Execution Timing**
- Individual test case timing
- Total algorithm execution time
- Overall testing performance metrics

### **Memory Management**
- Efficient file loading
- Smart algorithm detection
- Resource cleanup

### **Error Handling**
- Graceful failure handling
- Detailed error messages
- Continue testing on errors

## 🎯 **Supported Algorithm Categories**

### **Array/String Problems (22)**
- Two Sum, Valid Parentheses, Valid Anagram
- Maximum Subarray, Three Sum, Group Anagrams
- Longest Substring, Missing Number, Product of Array

### **Dynamic Programming (10)**
- Climbing Stairs, Coin Change, House Robber
- Unique Paths, Decode Ways, Word Break
- Longest Increasing Subsequence

### **Tree Problems (10)**
- Invert Binary Tree, Maximum Depth
- Same Tree, Validate BST, LCA problems
- Subtree validation, Level Order Traversal

### **Advanced Algorithms (7)**
- Linked List operations, Graph problems
- Binary Search variations, Interval problems
- Advanced data structures (Trie)

## 🚨 **Troubleshooting**

### **Common Issues**

1. **"Algorithm file not found"**
   - Check if the Python file exists
   - Verify the algorithm name matches exactly
   - Use `python test_runner.py list` to see available names

2. **"No test cases found"**
   - Ensure test cases are in the `test_cases/` folder
   - Check file naming convention: `AlgorithmName.testcases.txt`

3. **Import errors**
   - Verify Python environment has required packages
   - Check file permissions and paths

### **Debug Mode**
```bash
# Run with verbose output
python -v test_runner.py TwoSum

# Check file structure
ls -la test_cases/
ls -la *.py
```

## 🔄 **Maintenance**

### **Adding New Algorithms**
1. Create algorithm file (e.g., `NewAlgorithm.py`)
2. Create test cases file: `test_cases/NewAlgorithm.testcases.txt`
3. Add to `test_config.py` ALGORITHM_MAPPING
4. Test with `python test_runner.py NewAlgorithm`

### **Updating Test Cases**
1. Modify `.testcases.txt` files as needed
2. Re-run tests to ensure consistency
3. Update expected outputs if algorithm behavior changes

### **Extending the System**
- Add new test case formats
- Implement custom validation logic
- Add performance benchmarking
- Integrate with CI/CD systems

## 📚 **Examples**

### **Basic Testing Session**
```bash
# Check setup
python test_config.py

# List algorithms
python test_runner.py list

# Test a simple algorithm
python test_runner.py TwoSum

# Test a complex algorithm
python test_runner.py LongestIncreasingSubsequence

# Run all tests
python test_runner.py all
```

### **Batch Testing**
```bash
# Test multiple algorithms
for alg in TwoSum ValidParentheses ValidAnagram; do
    echo "Testing $alg..."
    python test_runner.py $alg
done
```

### **Results Analysis**
```bash
# Generate comprehensive report
python test_runner.py save

# View results
cat test_results.json | python -m json.tool
```

## 🎉 **Benefits of New System**

1. **Better Organization**: Test cases separated from code
2. **Easier Testing**: Simple commands for any algorithm
3. **Comprehensive Coverage**: All edge cases and scenarios
4. **Professional Quality**: Production-ready testing framework
5. **Easy Maintenance**: Simple to add new algorithms
6. **Performance Insights**: Timing and execution metrics
7. **Error Handling**: Robust error detection and reporting

---

**Ready to test your Blind 75 algorithms? Start with `python test_config.py` to validate your setup! 🚀**
