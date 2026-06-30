# CodeArena Learning Guide

Welcome to CodeArena! This guide covers everything you need to improve your programming skills.

---

## Problem-Solving Strategies

### The 5-Step Method
1. **Understand** — Read the problem twice. Identify inputs, outputs, and constraints.
2. **Examples** — Work through 2-3 examples by hand.
3. **Break Down** — Split into smaller subproblems.
4. **Code** — Start with brute force, then optimize.
5. **Test** — Verify edge cases: empty inputs, single elements, large values, duplicates.

### Common Mistakes to Avoid
- Rushing to code without understanding the problem
- Ignoring edge cases (empty arrays, negative numbers, overflow)
- Not testing with multiple examples
- Over-engineering solutions

---

## Programming Fundamentals

### Python Basics
```python
# Variables and Types
name = "Alice"          # str
age = 25                # int
height = 5.7            # float
is_student = True       # bool

# Lists
fruits = ["apple", "banana", "cherry"]
fruits.append("date")   # Add to end
fruits[0]               # Access: "apple"
fruits[-1]              # Last element: "date"

# Dictionaries
person = {"name": "Alice", "age": 25}
person["name"]          # Access: "Alice"
person.get("email", "N/A")  # With default

# Loops
for i in range(5):      # 0, 1, 2, 3, 4
    print(i)

while condition:
    do_something()

# List Comprehension
squares = [x**2 for x in range(10)]
evens = [x for x in range(10) if x % 2 == 0]
```

### String Operations
```python
s = "Hello World"
s.upper()               # "HELLO WORLD"
s.lower()               # "hello world"
s.split()               # ["Hello", "World"]
"-".join(["a", "b"])    # "a-b"
s.replace("H", "J")     # "Jello World"
s[0:5]                  # "Hello" (slicing)
```

### Error Handling
```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
except Exception as e:
    print(f"Error: {e}")
finally:
    print("Always runs")
```

---

## Common Algorithm Patterns

### Two Pointers
Use when you need to find pairs in sorted arrays.
```python
def two_sum_sorted(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        curr = nums[left] + nums[right]
        if curr == target:
            return [left, right]
        elif curr < target:
            left += 1
        else:
            right -= 1
    return []
```

### Sliding Window
Use for substring/subarray problems with contiguous elements.
```python
def max_subarray_sum(nums, k):
    window_sum = sum(nums[:k])
    max_sum = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        max_sum = max(max_sum, window_sum)
    return max_sum
```

### Binary Search
Use on sorted data for O(log n) lookup.
```python
def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

### Dynamic Programming
Use for problems with overlapping subproblems.
```python
# Fibonacci
def fibonacci(n):
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]
```

### BFS / DFS
Use for graph/tree traversal.
```python
# BFS - Shortest path
from collections import deque
def bfs(graph, start):
    visited = set([start])
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
```

---

## Data Structures Cheat Sheet

| Structure | Access | Search | Insert | Delete | Use Case |
|-----------|--------|--------|--------|--------|----------|
| Array | O(1) | O(n) | O(n) | O(n) | Index-based access |
| Linked List | O(n) | O(n) | O(1) | O(1) | Frequent insert/delete |
| Hash Map | N/A | O(1) | O(1) | O(1) | Key-value lookup |
| Stack | O(n) | O(n) | O(1) | O(1) | LIFO operations |
| Queue | O(n) | O(n) | O(1) | O(1) | FIFO operations |
| Binary Tree | O(log n) | O(log n) | O(log n) | O(log n) | Sorted data |
| Heap | O(1) max | O(n) | O(log n) | O(log n) | Priority queue |

---

## Computer Science Theory

### Big O Notation
- **O(1)** — Constant time (hash map lookup)
- **O(log n)** — Logarithmic (binary search)
- **O(n)** — Linear (single loop)
- **O(n log n)** — Linearithmic (merge sort)
- **O(n^2)** — Quadratic (nested loops)
- **O(2^n)** — Exponential (recursive Fibonacci)

### OOP Principles
1. **Encapsulation** — Bundle data and methods, hide internals
2. **Inheritance** — Create new classes from existing ones
3. **Polymorphism** — Same interface, different implementations
4. **Abstraction** — Hide complexity, show only essentials

### Design Patterns
- **Singleton** — Only one instance of a class
- **Factory** — Create objects without specifying exact class
- **Observer** — Notify subscribers when state changes
- **Strategy** — Swap algorithms at runtime

---

## Aptitude & Logic

### Number Series Patterns
- Arithmetic: +d each step (2, 5, 8, 11, ...)
- Geometric: ×r each step (2, 6, 18, 54, ...)
- Fibonacci: sum of previous two (1, 1, 2, 3, 5, ...)
- Square: n^2 (1, 4, 9, 16, 25, ...)

### Logical Reasoning
- **If A then B** — Contrapositive: If not B then not A
- **All A are B** — Some B are A (not necessarily all)
- **Some A are B** — Some B are A

### Percentage Tips
- x% of y = y% of x
- Successive percentages: 10% + 20% = 32% (not 30%)

---

## Study Roadmap

### Week 1-2: Foundations
- [ ] Variables, data types, operators
- [ ] Loops (for, while) and conditionals
- [ ] Functions and scope
- [ ] Basic string operations

### Week 3-4: Core Concepts
- [ ] Lists, dictionaries, sets
- [ ] List comprehensions
- [ ] Error handling (try/except)
- [ ] File I/O basics

### Week 5-6: Intermediate
- [ ] OOP (classes, inheritance)
- [ ] Sorting and searching algorithms
- [ ] Stack, queue, linked list
- [ ] Big O notation

### Week 7-8: Advanced
- [ ] Trees and graphs
- [ ] Dynamic programming
- [ ] Recursion and backtracking
- [ ] System design basics

### Week 9-12: Practice
- [ ] Solve 50+ problems on CodeArena
- [ ] Focus on one topic at a time
- [ ] Time yourself (aim for < 30 min per medium)
- [ ] Review solutions and learn patterns

---

## Tips for Success

1. **Code daily** — Even 30 minutes builds momentum
2. **Review solutions** — After solving, read other approaches
3. **Time yourself** — Build speed under pressure
4. **Teach others** — Explaining solidifies understanding
5. **Don't memorize** — Focus on patterns, not specific solutions
6. **Use hints wisely** — Try without hints first, but don't get stuck for hours
7. **Track progress** — Use the Reports feature to monitor improvement
8. **Join the leaderboard** — Compete with others to stay motivated

---

## Useful Resources

- [Python Documentation](https://docs.python.org/3/)
- [LeetCode Problems](https://leetcode.com/problemset/)
- [HackerRank Practice](https://www.hackerrank.com/domains)
- [Big O Cheat Sheet](https://www.bigocheatsheet.com/)
- [Visualgo - Algorithm Visualization](https://visualgo.net/)
