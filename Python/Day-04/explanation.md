# Day 04 – For Loops, Nested Loops, Loop Control & Built-in Functions

## 1. For Loops in Python

A `for` loop is used to iterate over a sequence or iterable, such as a string, list, tuple, or range.

Unlike a `while` loop, where we generally manage the condition and counter ourselves, a `for` loop automatically moves to the next item in the iterable.

### Syntax

```python
for variable in iterable:
    # Code to execute
```

### Example 1: Print numbers from 1 to 5

```python
for i in range(1, 6):
    print(i)
```

Output:

```text
1
2
3
4
5
```

### Understanding range()

The `range()` function generates a sequence of integers.

It has three common forms:

| Syntax | Meaning |
|---|---|
| `range(5)` | 0 to 4 |
| `range(1, 6)` | 1 to 5 |
| `range(1, 10, 2)` | 1, 3, 5, 7, 9 |

General syntax:

```python
range(start, stop, step)
```

- `start`: Starting value (default is 0).
- `stop`: Ending boundary, which is excluded.
- `step`: Difference between consecutive values (default is 1).

### Example 2: Iterate over a string

```python
name = "Akshat"

for character in name:
    print(character)
```

Output:

```text
A
k
s
h
a
t
```

A `for` loop can directly access each character of a string.

### For Loop vs While Loop

| For Loop | While Loop |
|---|---|
| Iterates over an iterable | Executes while a condition is True |
| Commonly used for sequences | Useful when repetition depends on a condition |
| Automatically gets the next item | Counter or condition generally needs manual updating |

---

## 2. Nested Loops

A nested loop means placing one loop inside another loop.

The inner loop executes completely for every iteration of the outer loop.

### Example 1: Basic nested loop

```python
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)
```

Output:

```text
1 1
1 2
1 3
2 1
2 2
2 3
3 1
3 2
3 3
```

### Understanding execution

1. Outer loop starts with `i = 1`.
2. Inner loop executes with `j = 1, 2, 3`.
3. Outer loop changes to `i = 2`.
4. Inner loop executes again.
5. This continues until the outer loop finishes.

If the outer loop runs 3 times and the inner loop runs 3 times for every outer iteration:

Total inner-loop executions = 3 × 3 = 9.

### Example 2: Pattern printing

```python
for i in range(1, 5):
    for j in range(i):
        print("*", end=" ")
    print()
```

Output:

```text
*
* *
* * *
* * * *
```

Explanation:

- The outer loop controls the number of rows.
- The inner loop controls the number of stars in each row.
- `end=" "` prevents `print()` from moving to a new line.
- The empty `print()` moves to the next line after each row.

### Example 3: Multiplication tables

```python
for i in range(2, 4):
    for j in range(1, 11):
        print(i, "x", j, "=", i * j)
    print("----------")
```

This prints multiplication tables of 2 and 3.

### Applications of Nested Loops

- Matrix operations.
- Working with rows and columns.
- Pattern printing.
- Comparing elements in collections.
- Generating combinations.

### Time Complexity

If an outer loop executes `n` times and an inner loop executes `m` times for every outer iteration, the inner-loop body executes `n × m` times.

When both loops scale with `n`, the time complexity is often O(n²).

---

## 3. break, continue and pass

These three statements control how Python executes code inside loops and other blocks.

### 3.1 break

The `break` statement immediately terminates the nearest enclosing loop.

Example:

```python
for i in range(1, 6):
    if i == 4:
        break

    print(i)
```

Output:

```text
1
2
3
```

When `i` becomes 4, the loop terminates.

### 3.2 continue

The `continue` statement skips the remaining statements in the current iteration and moves to the next iteration.

Example: Print odd numbers from 1 to 10.

```python
for i in range(1, 11):
    if i % 2 == 0:
        continue

    print(i)
```

Output:

```text
1
3
5
7
9
```

When the number is even, Python skips the `print()` statement.

### 3.3 pass

The `pass` statement does nothing. It is used as a placeholder when a statement or block is required syntactically but its implementation is not ready.

Example:

```python
for i in range(5):
    pass

print("Program completed")
```

Output:

```text
Program completed
```

Another example:

```python
age = 21

if age >= 18:
    pass
else:
    print("Not eligible")
```

### Comparison

| Statement | Behaviour |
|---|---|
| `break` | Terminates the nearest enclosing loop |
| `continue` | Skips the current iteration |
| `pass` | Does nothing; acts as a placeholder |

### Important: break in Nested Loops

```python
for i in range(1, 4):
    for j in range(1, 4):
        if j == 2:
            break

        print(i, j)
```

The `break` statement terminates only the inner loop, not the outer loop.

This is an important concept when working with nested loops.

---

## 4. Built-in Functions in Python

Python provides several ready-made functions that perform common operations.

These are called built-in functions.

Some built-in functions already used in previous lessons include:

```python
print()
input()
type()
int()
float()
str()
```

### 4.1 Basic Built-in Functions

| Function | Purpose | Example |
|---|---|---|
| `print()` | Displays output | `print("Hello")` |
| `input()` | Accepts user input | `input("Name: ")` |
| `type()` | Returns an object's type | `type(10)` |
| `id()` | Returns an object's identity | `id(x)` |
| `len()` | Returns the length | `len("Python")` |
| `range()` | Generates a range of integers | `range(1, 5)` |

Example:

```python
name = "Akshat"

print(len(name))
print(type(name))
```

Output:

```text
6
<class 'str'>
```

### 4.2 Mathematical Built-in Functions

| Function | Purpose | Example |
|---|---|---|
| `abs()` | Returns absolute value | `abs(-10)` → `10` |
| `round()` | Rounds a number | `round(3.14159, 2)` → `3.14` |
| `pow()` | Calculates power | `pow(2, 3)` → `8` |
| `min()` | Returns minimum value | `min(10, 20, 5)` → `5` |
| `max()` | Returns maximum value | `max(10, 20, 5)` → `20` |
| `sum()` | Adds iterable elements | `sum([1, 2, 3])` → `6` |

Example:

```python
numbers = [10, 20, 30, 40, 50]

print(sum(numbers))
print(max(numbers))
print(min(numbers))
print(abs(-25))
```

### 4.3 Type Conversion Functions

These functions convert values from one data type to another when the conversion is supported.

```python
age = "21"

print(int(age))
print(float(age))
print(str(100))
print(bool(1))
```

Output:

```text
21
21.0
100
True
```

Not every conversion is valid.

For example:

```python
int("hello")
```

This raises a `ValueError`.

### 4.4 Collection-related Built-in Functions

| Function | Purpose |
|---|---|
| `sorted()` | Returns a new sorted list |
| `enumerate()` | Provides index and value while iterating |
| `zip()` | Iterates over multiple iterables together |
| `list()` | Creates a list |
| `tuple()` | Creates a tuple |
| `set()` | Creates a set |
| `dict()` | Creates a dictionary |

#### Example 1: sorted()

```python
numbers = [5, 2, 8, 1, 3]

result = sorted(numbers)

print(result)
print(numbers)
```

Output:

```text
[1, 2, 3, 5, 8]
[5, 2, 8, 1, 3]
```

`sorted()` returns a new sorted list and does not modify the original list.

#### Example 2: enumerate()

```python
names = ["Akshat", "Rahul", "Aman"]

for index, name in enumerate(names):
    print(index, name)
```

Output:

```text
0 Akshat
1 Rahul
2 Aman
```

`enumerate()` provides both the index and the corresponding value.

#### Example 3: zip()

```python
names = ["Akshat", "Rahul", "Aman"]
ages = [21, 22, 23]

for name, age in zip(names, ages):
    print(name, age)
```

Output:

```text
Akshat 21
Rahul 22
Aman 23
```

`zip()` combines corresponding elements from multiple iterables.

By default, iteration stops when the shortest iterable is exhausted.

### 4.5 Built-in Functions vs Methods

A built-in function is called directly:

```python
len("Python")
```

A method is associated with an object and is called using dot notation:

```python
"python".upper()
```

Here:

- `len()` is a built-in function.
- `.upper()` is a string method.

You can find the complete list of built-in functions in the official Python documentation:

https://docs.python.org/3/library/functions.html

---

## 5. Practical Assignments Completed

The following assignments were practised during Day-04:

### Assignment 1: Number calculator

- Take a number as input.
- Print numbers from 1 to n.
- Calculate their sum.
- Calculate the square of each number.

### Assignment 2: Multiplication table

- Take a number as input.
- Print its multiplication table from 1 to 10 using a `for` loop.

### Assignment 3: Pattern printing

Print a triangle pattern using nested loops.

```text
*
* *
* * *
* * * *
* * * * *
```

### Assignment 4: Prime number checker

- Take a number as input.
- Check whether it is prime.
- Use a loop and `break` to stop checking once a divisor is found.
- Handle numbers less than or equal to 1 separately.

### Assignment 5: Built-in functions

Given:

```python
numbers = [12, 45, 7, 89, 23, 45, 2]
```

Practise:

- `len()` to find the length.
- `max()` to find the maximum.
- `min()` to find the minimum.
- `sum()` to calculate the sum.
- `sorted()` to sort the list.
- `abs()` to calculate an absolute value.
- `enumerate()` to print each element with its index.

---

## 6. Important Learnings and Coding Practices

1. Use `for` loops when iterating over sequences or known ranges.
2. Use nested loops when working with rows, columns, matrices, or patterns.
3. `break` exits the nearest enclosing loop.
4. `continue` skips the current iteration.
5. `pass` is a placeholder and performs no operation.
6. Use built-in functions instead of unnecessarily implementing common operations yourself.
7. Avoid naming variables after built-in functions.

**Important example:**

Avoid:

```python
sum = 0
```

Prefer:

```python
total = 0
```

Using `sum` as a variable name overwrites access to Python's built-in `sum()` function within that scope.

---

## 7. Day-04 Key Takeaways

Today's learning covered:

- Iteration using `for` loops.
- Generating sequences using `range()`.
- Iterating over strings and other iterables.
- Nested loops and their execution flow.
- Pattern printing using nested loops.
- Loop control using `break`, `continue`, and `pass`.
- Common Python built-in functions.
- Mathematical and collection-related functions.
- Difference between built-in functions and object methods.
- Flag-based logic for problems such as prime-number checking.

**Next:** Continue with the next Python lesson and practise the concepts independently before moving forward.