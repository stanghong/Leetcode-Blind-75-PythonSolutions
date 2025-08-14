# 🐍 Python Cheatsheet for LeetCode & Competitive Programming

## 📚 **Data Structures**

### **Lists**
```python
# Creation
nums = [1, 2, 3, 4, 5]
empty_list = []
list_from_range = list(range(10))

# Common operations
nums.append(6)           # [1, 2, 3, 4, 5, 6]
nums.insert(0, 0)       # [0, 1, 2, 3, 4, 5, 6]
nums.pop()              # Returns 6, removes from end
nums.pop(0)             # Returns 0, removes from index 0
nums.remove(3)          # Removes first occurrence of 3
nums.extend([7, 8])     # [1, 2, 4, 5, 7, 8]

# Slicing
nums[1:4]               # [2, 4, 5]
nums[::-1]              # Reverse: [8, 7, 5, 4, 2, 1]
nums[::2]               # Every 2nd element: [1, 4, 7]

# List comprehensions
squares = [x**2 for x in range(5)]        # [0, 1, 4, 9, 16]
evens = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]
```

### **Dictionaries (Hash Maps)**
```python
# Creation
counts = {}
counts = dict()
counts = {'a': 1, 'b': 2}

# Common operations
counts['c'] = 3         # Add/update key-value
counts.get('d', 0)      # Get value, default 0 if key doesn't exist
counts.setdefault('e', 0)  # Set default if key doesn't exist
del counts['a']          # Remove key-value pair
counts.pop('b')          # Remove and return value

# Iteration
for key in counts:       # Iterate keys
for key, value in counts.items():  # Iterate key-value pairs
for value in counts.values():      # Iterate values

# Dictionary comprehensions
square_dict = {x: x**2 for x in range(5)}  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}
```

### **Sets**
```python
# Creation
unique_nums = {1, 2, 3, 3, 4}  # {1, 2, 3, 4} (duplicates removed)
empty_set = set()

# Common operations
unique_nums.add(5)       # Add element
unique_nums.remove(1)    # Remove element (raises error if not found)
unique_nums.discard(1)   # Remove element (no error if not found)
unique_nums.pop()        # Remove and return arbitrary element

# Set operations
set1 = {1, 2, 3}
set2 = {3, 4, 5}
set1 | set2              # Union: {1, 2, 3, 4, 5}
set1 & set2              # Intersection: {3}
set1 - set2              # Difference: {1, 2}
set1 ^ set2              # Symmetric difference: {1, 2, 4, 5}
```

### **Tuples**
```python
# Creation (immutable)
point = (3, 4)
x, y = point             # Unpacking: x=3, y=4
coordinates = (1, 2, 3)

# Common use cases
return (min_val, max_val)  # Return multiple values
for i, (key, value) in enumerate(dict.items()):  # Enumerate with unpacking
```

### **Stacks & Queues**
```python
# Stack (using list)
stack = []
stack.append(1)          # Push
stack.append(2)
top = stack.pop()        # Pop: returns 2

# Queue (using collections.deque)
from collections import deque
queue = deque()
queue.append(1)          # Enqueue
queue.append(2)
first = queue.popleft()  # Dequeue: returns 1

# Priority Queue (using heapq)
import heapq
pq = []
heapq.heappush(pq, 3)   # Push
heapq.heappush(pq, 1)
heapq.heappush(pq, 2)
smallest = heapq.heappop(pq)  # Pop smallest: returns 1
```

## 🔢 **Numeric Operations**

### **Math Functions**
```python
import math

# Basic math
abs(-5)                  # 5
max(1, 2, 3)            # 3
min(1, 2, 3)            # 1
sum([1, 2, 3, 4])      # 10
pow(2, 3)               # 8 (2^3)
divmod(7, 3)            # (2, 1) - quotient and remainder

# Math module
math.ceil(3.7)          # 4
math.floor(3.7)         # 3
math.sqrt(16)           # 4.0
math.gcd(12, 18)        # 6
math.lcm(12, 18)        # 36 (Python 3.9+)
math.factorial(5)       # 120
```

### **Number Types & Conversion**
```python
# Type conversion
int(3.7)                # 3
float(3)                # 3.0
str(123)                # "123"

# Binary, hex, octal
bin(10)                 # "0b1010"
hex(255)                # "0xff"
oct(8)                  # "0o10"

# Infinity
float('inf')            # Positive infinity
float('-inf')           # Negative infinity
```

## 🔄 **Iteration & Loops**

### **For Loops**
```python
# Basic iteration
for i in range(5):      # 0, 1, 2, 3, 4
    print(i)

# Enumerate
for i, value in enumerate(['a', 'b', 'c']):
    print(f"{i}: {value}")  # 0: a, 1: b, 2: c

# Zip
names = ['Alice', 'Bob', 'Charlie']
ages = [25, 30, 35]
for name, age in zip(names, ages):
    print(f"{name} is {age} years old")

# Dictionary iteration
for key, value in {'a': 1, 'b': 2}.items():
    print(f"{key}: {value}")
```

### **While Loops**
```python
# Basic while loop
i = 0
while i < 5:
    print(i)
    i += 1

# Break and continue
for i in range(10):
    if i == 3:
        continue        # Skip 3
    if i == 7:
        break          # Stop at 7
    print(i)
```

## 🧮 **String Operations**

### **String Methods**
```python
# Basic operations
s = "Hello World"
s.upper()               # "HELLO WORLD"
s.lower()               # "hello world"
s.title()               # "Hello World"
s.capitalize()          # "Hello world"

# Search and replace
s.find("World")         # 6 (index of first occurrence)
s.replace("World", "Python")  # "Hello Python"
s.count("l")            # 3 (count occurrences)

# Splitting and joining
s.split()               # ["Hello", "World"]
s.split("o")            # ["Hell", " W", "rld"]
" ".join(["Hello", "World"])  # "Hello World"

# Stripping whitespace
"  hello  ".strip()     # "hello"
"  hello  ".lstrip()    # "hello  "
"  hello  ".rstrip()    # "  hello"
```

### **String Formatting**
```python
# f-strings (Python 3.6+)
name = "Alice"
age = 25
f"{name} is {age} years old"  # "Alice is 25 years old"

# .format() method
"{} is {} years old".format(name, age)

# % operator (old style)
"%s is %d years old" % (name, age)
```

## 🔍 **Searching & Sorting**

### **Built-in Functions**
```python
# Searching
nums = [1, 3, 5, 7, 9]
3 in nums               # True
nums.index(3)           # 1 (index of first occurrence)

# Sorting
nums = [3, 1, 4, 1, 5, 9, 2, 6]
sorted(nums)            # [1, 1, 2, 3, 4, 5, 6, 9] (returns new list)
nums.sort()             # Sorts in place
nums.sort(reverse=True) # Descending order

# Custom sorting
words = ['cat', 'dog', 'elephant', 'ant']
sorted(words, key=len)  # ['ant', 'cat', 'dog', 'elephant']
sorted(words, key=lambda x: x[-1])  # Sort by last character
```

### **Binary Search**
```python
import bisect

nums = [1, 3, 5, 7, 9, 11, 13, 15]
bisect.bisect_left(nums, 6)   # 3 (insertion point for 6)
bisect.bisect_right(nums, 6)  # 3 (insertion point for 6)
bisect.insort_left(nums, 6)   # Insert 6 at position 3
```

## 🌳 **Tree & Graph Structures**

### **Binary Tree Node**
```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Create a simple tree
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
```

### **Linked List Node**
```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Create a linked list
head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
```

### **Graph Representation**
```python
# Adjacency list
graph = {
    0: [1, 2],
    1: [0, 2, 3],
    2: [0, 1, 3],
    3: [1, 2]
}

# Adjacency matrix
graph_matrix = [
    [0, 1, 1, 0],
    [1, 0, 1, 1],
    [1, 1, 0, 1],
    [0, 1, 1, 0]
]
```

## 🚀 **Advanced Python Features**

### **Lambda Functions**
```python
# Basic lambda
add = lambda x, y: x + y
add(3, 4)               # 7

# With built-in functions
nums = [1, 2, 3, 4, 5]
filtered = list(filter(lambda x: x % 2 == 0, nums))  # [2, 4]
mapped = list(map(lambda x: x**2, nums))             # [1, 4, 9, 16, 25]
```

### **Decorators**
```python
def timer(func):
    def wrapper(*args, **kwargs):
        import time
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    import time
    time.sleep(1)
    return "Done"
```

### **Generators**
```python
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# Usage
for num in fibonacci(10):
    print(num, end=" ")  # 0 1 1 2 3 5 8 13 21 34
```

## 📦 **Useful Collections**

### **defaultdict**
```python
from collections import defaultdict

# Count occurrences
counts = defaultdict(int)
for char in "hello":
    counts[char] += 1
# Result: {'h': 1, 'e': 1, 'l': 2, 'o': 1}

# Group by
groups = defaultdict(list)
for item in [('a', 1), ('b', 2), ('a', 3)]:
    groups[item[0]].append(item[1])
# Result: {'a': [1, 3], 'b': [2]}
```

### **Counter**
```python
from collections import Counter

# Count elements
counts = Counter(['a', 'b', 'a', 'c', 'b', 'a'])
# Result: Counter({'a': 3, 'b': 2, 'c': 1})

# Most common
counts.most_common(2)   # [('a', 3), ('b', 2)]
```

### **OrderedDict**
```python
from collections import OrderedDict

# Maintains insertion order (Python 3.7+ dicts do this by default)
ordered = OrderedDict()
ordered['first'] = 1
ordered['second'] = 2
ordered['third'] = 3
```

## 🔧 **Common Algorithms**

### **Two Pointers**
```python
def two_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        curr_sum = nums[left] + nums[right]
        if curr_sum == target:
            return [left, right]
        elif curr_sum < target:
            left += 1
        else:
            right -= 1
    return [-1, -1]
```

### **Sliding Window**
```python
def max_sum_subarray(nums, k):
    if len(nums) < k:
        return 0
    
    # Calculate sum of first window
    window_sum = sum(nums[:k])
    max_sum = window_sum
    
    # Slide the window
    for i in range(k, len(nums)):
        window_sum = window_sum - nums[i - k] + nums[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum
```

### **Depth-First Search (DFS)**
```python
def dfs_recursive(node, visited=None):
    if visited is None:
        visited = set()
    
    if node is None or node in visited:
        return
    
    visited.add(node)
    print(node.val)  # Process node
    
    # Visit neighbors
    if hasattr(node, 'left'):
        dfs_recursive(node.left, visited)
    if hasattr(node, 'right'):
        dfs_recursive(node.right, visited)

def dfs_iterative(root):
    if not root:
        return
    
    stack = [root]
    visited = set()
    
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            print(node.val)  # Process node
            
            # Add neighbors to stack
            if hasattr(node, 'right') and node.right:
                stack.append(node.right)
            if hasattr(node, 'left') and node.left:
                stack.append(node.left)
```

### **Breadth-First Search (BFS)**
```python
from collections import deque

def bfs(root):
    if not root:
        return
    
    queue = deque([root])
    visited = set()
    
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            print(node.val)  # Process node
            
            # Add neighbors to queue
            if hasattr(node, 'left') and node.left:
                queue.append(node.left)
            if hasattr(node, 'right') and node.right:
                queue.append(node.right)
```

## 🎯 **LeetCode-Specific Patterns**

### **Monotonic Stack**
```python
def next_greater_element(nums):
    stack = []
    result = [-1] * len(nums)
    
    for i in range(len(nums)):
        while stack and nums[stack[-1]] < nums[i]:
            result[stack.pop()] = nums[i]
        stack.append(i)
    
    return result
```

### **Prefix Sum**
```python
def prefix_sum(nums):
    prefix = [0] * (len(nums) + 1)
    for i in range(len(nums)):
        prefix[i + 1] = prefix[i] + nums[i]
    return prefix

# Get sum of subarray from index i to j
def range_sum(prefix, i, j):
    return prefix[j + 1] - prefix[i]
```

### **Kadane's Algorithm**
```python
def kadane(nums):
    max_curr = max_global = nums[0]
    
    for num in nums[1:]:
        max_curr = max(num, max_curr + num)
        max_global = max(max_global, max_curr)
    
    return max_global
```

## ⚡ **Performance Tips**

### **Optimizations**
```python
# Use sets for O(1) lookups
if item in set_data:    # O(1)
    pass
if item in list_data:   # O(n)
    pass

# List comprehension vs loop
# Faster:
result = [x**2 for x in range(1000)]

# Slower:
result = []
for x in range(1000):
    result.append(x**2)

# Use deque for O(1) operations on both ends
from collections import deque
queue = deque()          # O(1) append/pop from both ends
```

### **Memory Management**
```python
# Generator expressions for large datasets
# Memory efficient:
sum(x**2 for x in range(1000000))

# Memory intensive:
sum([x**2 for x in range(1000000)])

# Use __slots__ for classes with many instances
class Point:
    __slots__ = ['x', 'y']
    def __init__(self, x, y):
        self.x = x
        self.y = y
```

## 🧪 **Testing & Debugging**

### **Assertions**
```python
def divide(a, b):
    assert b != 0, "Division by zero"
    return a / b

# Custom assertion
def assert_sorted(nums):
    assert all(nums[i] <= nums[i+1] for i in range(len(nums)-1)), "Not sorted"
```

### **Debugging**
```python
import pdb

def debug_function():
    x = 5
    pdb.set_trace()  # Breakpoint here
    y = x * 2
    return y

# Common pdb commands:
# n (next), s (step), c (continue), p variable_name, l (list)
```

## 📝 **Common Interview Patterns**

### **Template for Tree Problems**
```python
def solve_tree_problem(root):
    if not root:
        return 0  # or appropriate base case
    
    # Process current node
    current_result = process_node(root)
    
    # Recursively solve subproblems
    left_result = solve_tree_problem(root.left)
    right_result = solve_tree_problem(root.right)
    
    # Combine results
    return combine_results(current_result, left_result, right_result)
```

### **Template for Array Problems**
```python
def solve_array_problem(nums):
    if not nums:
        return 0  # or appropriate base case
    
    # Initialize variables
    result = initial_value
    current = initial_value
    
    # Process each element
    for num in nums:
        # Update current state
        current = update_state(current, num)
        # Update result
        result = update_result(result, current)
    
    return result
```

### **Template for Dynamic Programming**
```python
def dp_solution(nums):
    n = len(nums)
    dp = [0] * n  # or 2D array for 2D problems
    
    # Base cases
    dp[0] = nums[0]
    if n > 1:
        dp[1] = max(nums[0], nums[1])
    
    # Fill DP table
    for i in range(2, n):
        dp[i] = max(dp[i-1], dp[i-2] + nums[i])
    
    return dp[n-1]
```

---

## 🎯 **Quick Reference**

### **Time Complexities**
- List: append/pop - O(1), insert/delete - O(n)
- Set/Dict: add/remove/lookup - O(1) average
- Stack/Queue: push/pop - O(1)
- Heap: push/pop - O(log n)
- Binary Search: O(log n)
- DFS/BFS: O(V + E) for graphs, O(n) for trees

### **Space Complexities**
- Recursion: O(h) where h is height (can be O(n) for skewed trees)
- BFS: O(w) where w is maximum width
- DFS: O(h) where h is maximum depth

### **Common Python Built-ins**
- `enumerate()`, `zip()`, `map()`, `filter()`, `reduce()`
- `any()`, `all()`, `sorted()`, `reversed()`
- `min()`, `max()`, `sum()`, `len()`

---

*This cheatsheet covers the most commonly used Python features for LeetCode and competitive programming. Keep it handy during practice sessions! 🚀*
