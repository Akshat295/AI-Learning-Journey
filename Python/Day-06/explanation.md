# Day 06 — Python Functions

## 1. Introduction

Functions are reusable blocks of code designed to perform specific tasks.

They help us:
- Avoid code duplication.
- Improve code organization.
- Make programs modular and maintainable.
- Reuse logic across different parts of an application.

In AI Engineering, functions are useful for:
- Cleaning and preprocessing text.
- Validating API inputs.
- Calculating token usage.
- Processing documents.
- Generating embeddings.
- Building reusable ML pipelines.

## 2. Defining and Calling Functions

Python uses the `def` keyword to define a function.

```python
def greet():
    print("Hello, Welcome to AI Engineering.")

greet()
```

Important points:
- `def` defines a function.
- The function body is identified through indentation.
- Defining a function does not execute it.
- A function executes when it is called.

## 3. Parameters vs Arguments

**Parameters:** Variables declared in a function definition.

**Arguments:** Actual values passed when calling the function.

```python
def greet(name):
    print(f"Hello, {name}")

greet("Akshat")
```

Here:
- `name` is a parameter.
- `"Akshat"` is an argument.

## 4. Return vs Print

`print()` displays information on the screen, whereas `return` sends a value back to the caller.

Example using print:

```python
def add(a, b):
    print(a + b)

result = add(10, 20)
print(result)
```

Output:

```text
30
None
```

The function returns `None` implicitly because it has no return statement.

Example using return:

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

Output:

```text
30
```

Returned values can be stored, reused, passed to other functions, or processed further.

## 5. Types of Function Arguments

### A. Positional Arguments

Arguments are assigned based on their position.

```python
def student(name, age):
    print(name, age)

student("Akshat", 21)
```

### B. Keyword Arguments

Arguments are assigned using parameter names.

```python
student(age=21, name="Akshat")
```

The order of keyword arguments does not matter.

### C. Default Arguments

A parameter can have a default value.

```python
def greet(name="Guest"):
    print(f"Hello, {name}")

greet()
greet("Akshat")
```

If no argument is provided, Python uses the default value.

### D. *args

`*args` allows a function to accept any number of positional arguments.

```python
def calculate_sum(*args):
    print(args)
    return sum(args)

print(calculate_sum(10, 20, 30))
```

Inside the function, `args` is a tuple.

### E. **kwargs

`**kwargs` allows a function to accept any number of keyword arguments.

```python
def display_profile(**kwargs):
    print(kwargs)

display_profile(
    name="Akshat",
    age=21,
    role="Software Developer"
)
```

Inside the function, `kwargs` is a dictionary.

| Feature | *args | **kwargs |
|---|---|---|
| Accepts | Positional arguments | Keyword arguments |
| Internal type | Tuple | Dictionary |
| Example | `func(10, 20)` | `func(name="Akshat")` |

## 6. Mutable Default Argument Pitfall

Python evaluates default argument values when a function is defined, not every time it is called.

Consider:

```python
def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item("Python"))
print(add_item("Java"))
print(add_item("AI"))
```

Output:

```python
['Python']
['Python', 'Java']
['Python', 'Java', 'AI']
```

The same list is reused across function calls.

### Correct approach

Use `None` as the default value and create a new list inside the function.

```python
def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items
```

This avoids accidentally sharing mutable state between calls.

## 7. Variable Scope

Scope determines where a variable can be accessed.

### Global scope

A variable declared outside a function.

### Local scope

A variable declared inside a function.

```python
name = "Akshat"

def greet():
    message = "Hello"
    print(message)
    print(name)

greet()
```

Here:
- `name` is a global variable.
- `message` is a local variable.

Python also supports `global` and `nonlocal` keywords to modify variables in enclosing scopes. These will be explored further.

## 8. Assignment Overview

### Assignment 01 — Basic Calculator
Created separate functions for:
- Addition
- Subtraction
- Multiplication
- Division

Practised defining functions, parameters, return values, and basic validation.

### Assignment 02 — Student Grade Calculator
Created a function that accepts marks and returns a grade.

Practised conditional statements and input validation.

### Assignment 03 — Variable Arguments
Used `*args` to accept multiple numbers and calculate their average.

Practised variable-length positional arguments and tuple handling.

### Assignment 04 — Profile Generator
Used `**kwargs` to accept flexible profile information.

Practised keyword arguments and dictionary handling.

### Assignment 05 — Mutable Default Argument
Implemented a function using `None` as the default argument.

Understood why mutable default arguments can cause unexpected behaviour.

### Assignment 06 — Document Processor
Created a function to:
- Remove unnecessary whitespace.
- Convert text to lowercase.
- Return the cleaned document.

Practised combining string methods and reusable functions.

## 9. Important Takeaways

1. Functions improve modularity and code reuse.
2. Parameters are defined in functions; arguments are passed during calls.
3. `return` provides a reusable result, whereas `print()` displays information.
4. Python supports positional, keyword, default, `*args`, and `**kwargs` arguments.
5. `*args` collects positional arguments into a tuple.
6. `**kwargs` collects keyword arguments into a dictionary.
7. Mutable default arguments can unintentionally share state between calls.
8. Use `None` when a function needs a fresh mutable default value.
9. Local and global variables have different scopes.

## 10. Next Learning Topics

Day 08 will cover:
- Lambda functions.
- `map()`, `filter()`, and `reduce()`.
- Recursion.
- First-class functions.
- Higher-order functions.
- Functional programming concepts.

These concepts are useful when building data-processing pipelines and working with Python libraries used in AI Engineering.