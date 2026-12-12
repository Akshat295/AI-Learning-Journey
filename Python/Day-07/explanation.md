# Day 08 — Functional Programming in Python

## 1. Introduction

Functional programming is a programming approach where functions are treated as reusable building blocks for transforming and processing data.

Python supports functional programming through:
- Lambda functions.
- `map()`.
- `filter()`.
- `reduce()`.
- First-class functions.
- Higher-order functions.
- Recursion.

These concepts are useful in AI Engineering for text processing, dataset transformations, document preprocessing, and building data pipelines.

## 2. Lambda Functions

Lambda functions are small anonymous functions defined using the `lambda` keyword.

Syntax:

```python
lambda arguments: expression
```

Example:

```python
square = lambda n: n * n

print(square(5))  # 25
```

Lambda characteristics:
- Can accept multiple arguments.
- Contain a single expression.
- Automatically return the expression's result.
- Are useful for short operations.

Example:

```python
add = lambda a, b: a + b
maximum = lambda a, b: a if a > b else b
```

For complex logic, regular functions defined using `def` are preferable.

## 3. map()

`map()` applies a function to every element of an iterable.

Syntax:

```python
map(function, iterable)
```

Example:

```python
numbers = [1, 2, 3, 4, 5]

squares = map(lambda n: n ** 2, numbers)

print(list(squares))
```

Output:

```python
[1, 4, 9, 16, 25]
```

Important points:
- `map()` returns a map iterator in Python 3.
- It does not immediately create a list.
- It is lazy and processes values when consumed.
- `list()` converts the iterator into a list.

`map()` can also accept multiple iterables if the supplied function accepts the corresponding number of arguments.

## 4. filter()

`filter()` selects elements from an iterable based on a condition.

Syntax:

```python
filter(function, iterable)
```

Example:

```python
numbers = [1, 2, 3, 4, 5, 6]

even_numbers = filter(
    lambda n: n % 2 == 0,
    numbers
)

print(list(even_numbers))
```

Output:

```python
[2, 4, 6]
```

Important points:
- The function determines whether an element should be retained.
- Truthy results keep an element.
- Falsy results discard an element.
- `filter()` returns a lazy iterator in Python 3.

## 5. reduce()

`reduce()` repeatedly combines elements of an iterable into a single accumulated result.

It is available through the `functools` module.

Example:

```python
from functools import reduce

numbers = [1, 2, 3, 4, 5]

result = reduce(
    lambda x, y: x + y,
    numbers
)

print(result)  # 15
```

How it works:

```text
1 + 2 = 3
3 + 3 = 6
6 + 4 = 10
10 + 5 = 15
```

Example — finding the largest number:

```python
numbers = [12, 45, 7, 89, 23]

largest = reduce(
    lambda x, y: x if x > y else y,
    numbers
)

print(largest)  # 89
```

An optional initializer can be supplied:

```python
reduce(function, iterable, initializer)
```

For common operations, prefer built-ins like `sum()`, `min()`, and `max()` when they express the intent more clearly.

## 6. List Comprehensions vs Functional Operations

Python provides list comprehensions as a concise alternative to `map()` and `filter()`.

Using map:

```python
squares = list(map(lambda n: n ** 2, numbers))
```

Using list comprehension:

```python
squares = [n ** 2 for n in numbers]
```

Using filter:

```python
even_numbers = list(
    filter(lambda n: n % 2 == 0, numbers)
)
```

Using list comprehension:

```python
even_numbers = [n for n in numbers if n % 2 == 0]
```

List comprehensions are often more readable for simple transformations and filtering.

## 7. Recursion

Recursion occurs when a function calls itself to solve a smaller version of a problem.

Example — factorial:

```python
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)
```

Example:

```python
print(factorial(5))  # 120
```

Every recursive function requires:

1. Base case: Stops the recursion.
2. Recursive case: Calls the function with a smaller or simpler problem.

Without a base case, recursion may continue until Python raises a `RecursionError`.

### Recursion vs Iteration

Factorial can also be calculated using a loop.

```python
def factorial(n):
    result = 1

    for i in range(2, n + 1):
        result *= i

    return result
```

Iteration is generally more efficient for simple repetitive calculations in Python because recursion creates additional function-call frames.

Recursion is particularly useful for:
- Tree traversal.
- Nested structures.
- Divide-and-conquer algorithms.
- Recursive search problems.

## 8. First-Class Functions

In Python, functions are first-class objects.

This means functions can be:
- Assigned to variables.
- Passed as arguments.
- Returned from other functions.
- Stored in lists and dictionaries.

Example:

```python
def greet():
    return "Hello!"

message = greet

print(message())
```

Output:

```text
Hello!
```

Important distinction:

```python
message = greet    # Assigns function reference
message = greet()  # Executes function
```

## 9. Higher-Order Functions

A higher-order function is a function that either accepts another function as an argument or returns another function.

Example:

```python
def addition(a, b):
    return a + b

def calculate(num1, num2, operation):
    return operation(num1, num2)

print(calculate(10, 5, addition))
```

Output:

```text
15
```

Here, `calculate()` accepts another function as an argument.

Higher-order functions are useful for creating reusable and flexible code.

## 10. Assignment Overview

### Assignment 01 — Lambda Functions
Created lambda functions for:
- Squaring numbers.
- Finding the maximum of two numbers.
- Checking whether a number is even.

### Assignment 02 — map()
Used `map()` to:
- Calculate squares.
- Calculate cubes.
- Convert numbers into strings.

### Assignment 03 — filter()
Used `filter()` to:
- Extract even numbers.
- Extract numbers greater than 30.
- Extract numbers divisible by both 3 and 5.

### Assignment 04 — reduce()
Used `reduce()` to:
- Calculate the sum.
- Calculate the product.
- Find the largest number.

### Assignment 05 — Recursion
Implemented recursive functions for:
- Factorial.
- Sum of numbers from 1 to n.
- Countdown.

### Assignment 06 — Higher-Order Functions
Created a generic calculator accepting two numbers and an operation function.

### Assignment 07 — AI-Style Text Processing
Built a document-processing pipeline using:
- `filter()` to remove empty documents.
- `map()` to clean whitespace and lowercase text.
- `filter()` to retain documents containing more than two words.

## 11. Important Takeaways

1. Lambda functions are useful for short anonymous operations.
2. `map()` transforms every element of an iterable.
3. `filter()` selects elements based on a condition.
4. `reduce()` combines multiple elements into one result.
5. `map()` and `filter()` return lazy iterators in Python 3.
6. List comprehensions provide a readable alternative for simple transformations and filtering.
7. Recursion requires a base case and a recursive case.
8. Python functions are first-class objects.
9. Higher-order functions accept or return other functions.
10. Functional pipelines help organize data-processing operations.

## 12. Next Learning Topics

Day 09 will cover:
- Closures.
- Variable scope and the LEGB rule.
- `global` and `nonlocal`.
- Decorators.
- Function wrapping.
- Practical decorator implementation.

These concepts are important for understanding Python frameworks, reusable application logic, and advanced AI engineering code.