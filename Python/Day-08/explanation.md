# Day 09 — Closures, Scope and Decorators

## 1. Overview

This day focused on three important Python concepts:

- Variable scope and the LEGB rule
- Closures and the `global` and `nonlocal` keywords
- Decorators and function wrapping

These concepts are particularly useful when working with Python frameworks, backend applications, API development, logging, authentication, and AI application development.

---

## 2. Variable Scope and LEGB Rule

Variable scope determines where a variable can be accessed in a Python program.

Python follows the **LEGB rule** when searching for a variable.

### LEGB stands for:

1. **Local:** Variables defined inside the current function.
2. **Enclosing:** Variables defined in an outer function containing the current function.
3. **Global:** Variables defined at the module or file level.
4. **Built-in:** Names provided by Python, such as `print()`, `len()`, `sum()` and `range()`.

### Local Scope

Variables created inside a function are local to that function.

```python
def calculate():
    result = 100
    print(result)

calculate()
```

Trying to access `result` outside the function produces a `NameError`.

### Enclosing Scope

An inner function can access variables defined in its enclosing function.

```python
def outer():
    message = "Hello from outer"

    def inner():
        print(message)

    inner()

outer()
```

### Global Scope

Variables defined outside functions can be accessed inside functions.

```python
company = "Complynz"

def show_company():
    print(company)

show_company()
```

### Built-in Scope

Python provides built-in functions and objects that can be accessed without importing them.

```python
numbers = [10, 20, 30]

print(len(numbers))
print(sum(numbers))
```

---

## 3. Global Keyword

The `global` keyword allows a function to reassign a variable defined at the module level.

```python
count = 10

def update():
    global count
    count = 20

update()

print(count)
```

Output:

```text
20
```

Without `global`, an assignment to `count` inside the function would create a local variable.

### When to use it

Use `global` sparingly. Excessive global state can make applications harder to test, debug and maintain.

Passing values as arguments and returning updated values is generally a cleaner approach.

---

## 4. Nonlocal Keyword

The `nonlocal` keyword allows an inner function to modify a variable belonging to its nearest enclosing function scope.

```python
def outer():
    count = 10

    def inner():
        nonlocal count
        count = 20

    inner()
    print(count)

outer()
```

Output:

```text
20
```

### Difference between global and nonlocal

| Global | Nonlocal |
|---|---|
| Refers to module-level variables | Refers to enclosing function variables |
| Used to reassign global variables | Used to reassign enclosing variables |
| Works with module-level scope | Requires an enclosing function scope |

---

## 5. Closures

A closure is a function that retains access to variables from its enclosing scope even after the outer function has finished executing.

### Example

```python
def multiplier(factor):

    def multiply(number):
        return number * factor

    return multiply


double = multiplier(2)
triple = multiplier(3)

print(double(10))
print(triple(10))
```

Output:

```text
20
30
```

### How it works

1. `multiplier(2)` executes.
2. It creates the inner function `multiply`.
3. The inner function is returned.
4. The outer function finishes executing.
5. The returned function still has access to `factor = 2`.

Similarly, `triple` retains `factor = 3`.

### Practical applications of closures

- Creating configurable functions.
- Maintaining state without using global variables.
- Creating decorators.
- Building callbacks.
- Implementing reusable function factories.

### AI Engineering example

Closures can be used to create functions with different configuration values.

```python
def create_token_limiter(limit):

    def check_tokens(token_count):
        return token_count <= limit

    return check_tokens


free_user = create_token_limiter(1000)
premium_user = create_token_limiter(10000)

print(free_user(1500))
print(premium_user(1500))
```

Output:

```text
False
True
```

Each returned function remembers its own token limit.

---

## 6. Functions as First-Class Objects

Python treats functions as first-class objects.

This means functions can be:

- Assigned to variables.
- Passed as arguments.
- Returned from other functions.
- Stored in collections.

### Assigning a function to a variable

```python
def greet():
    print("Hello!")

say_hello = greet

say_hello()
```

Notice that `greet` is passed without parentheses. This refers to the function object rather than executing it.

### Passing functions as arguments

```python
def greet():
    print("Hello!")

def execute_function(func):
    func()

execute_function(greet)
```

A function that accepts another function as an argument or returns a function is called a higher-order function.

---

## 7. Decorators

A decorator is a function that wraps another function to add additional behaviour without directly modifying its original implementation.

Decorators are commonly used for:

- Logging
- Authentication
- Execution-time measurement
- Caching
- Validation
- Retry logic

### Creating a basic decorator

```python
def my_decorator(func):

    def wrapper():
        print("Before function execution")

        func()

        print("After function execution")

    return wrapper


def greet():
    print("Hello!")


greet = my_decorator(greet)

greet()
```

Output:

```text
Before function execution
Hello!
After function execution
```

### Understanding the execution flow

1. The original `greet` function is passed to `my_decorator`.
2. The parameter `func` refers to the original function.
3. The decorator defines an inner function called `wrapper`.
4. The decorator returns `wrapper`.
5. The name `greet` now refers to the returned wrapper function.
6. Calling `greet()` executes the wrapper and then the original function.

---

## 8. Decorator Syntax Using @

Python provides a cleaner syntax for applying decorators.

```python
def my_decorator(func):

    def wrapper():
        print("Before function execution")

        func()

        print("After function execution")

    return wrapper


@my_decorator
def greet():
    print("Hello!")


greet()
```

The following syntax:

```python
@my_decorator
def greet():
    print("Hello!")
```

Is equivalent to:

```python
def greet():
    print("Hello!")

greet = my_decorator(greet)
```

The `@` syntax is simply Python's decorator syntax.

---

## 9. Decorators with Arguments

A general-purpose decorator should work with functions accepting different numbers of positional and keyword arguments.

Python provides:

- `*args` to capture positional arguments.
- `**kwargs` to capture keyword arguments.

### Example

```python
def my_decorator(func):

    def wrapper(*args, **kwargs):

        print("Before execution")

        result = func(*args, **kwargs)

        print("After execution")

        return result

    return wrapper


@my_decorator
def add(a, b):
    return a + b


print(add(10, 20))
```

Output:

```text
Before execution
After execution
30
```

### Important points

- `*args` captures positional arguments.
- `**kwargs` captures keyword arguments.
- `func(*args, **kwargs)` forwards the original arguments.
- Returning `result` preserves the original function's return value.

---

## 10. functools.wraps

When a decorator replaces a function with a wrapper, the function's metadata can change.

For example, the decorated function may appear to have the name `wrapper` instead of its original name.

Python provides `functools.wraps` to preserve important metadata.

### Example

```python
from functools import wraps

def my_decorator(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


@my_decorator
def add(a, b):
    """Adds two numbers."""
    return a + b


print(add.__name__)
print(add.__doc__)
```

Output:

```text
add
Adds two numbers.
```

### Why use wraps?

It preserves useful metadata such as:

- Function name (`__name__`)
- Documentation (`__doc__`)
- Reference to the original function (`__wrapped__`)

**Best practice:** Use `@wraps(func)` when creating custom decorators.

---

## 11. Practical Decorator Implementations

### A. Execution-Time Decorator

Measures how long a function takes to execute.

```python
import time
from functools import wraps

def execution_time(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start = time.perf_counter()

        try:
            return func(*args, **kwargs)

        finally:
            end = time.perf_counter()

            print(
                f"{func.__name__} took "
                f"{end - start:.4f} seconds"
            )

    return wrapper


@execution_time
def process_documents():
    time.sleep(2)
    return "Documents processed"


print(process_documents())
```

`time.perf_counter()` is useful for measuring elapsed time with high resolution.

Possible applications:

- Measuring API execution time.
- Tracking document-processing performance.
- Measuring data preprocessing operations.
- Monitoring embedding generation and retrieval pipelines.

### B. Logging Decorator

Tracks function execution.

```python
from functools import wraps

def log_execution(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        print(f"Executing: {func.__name__}")

        result = func(*args, **kwargs)

        print(f"Completed: {func.__name__}")

        return result

    return wrapper


@log_execution
def generate_response(prompt):
    return f"AI response for: {prompt}"


response = generate_response("Explain machine learning")

print(response)
```

### C. Authentication Decorator

A simplified example of restricting function execution.

```python
from functools import wraps

def require_authentication(func):

    @wraps(func)
    def wrapper(user_authenticated, *args, **kwargs):

        if not user_authenticated:
            return "Access denied"

        return func(*args, **kwargs)

    return wrapper


@require_authentication
def access_dashboard():
    return "Welcome to dashboard"


print(access_dashboard(False))
print(access_dashboard(True))
```

This is a learning example. Production authentication must verify trusted identity and permissions rather than trusting a Boolean supplied by the caller.

---

## 12. Decorators in AI Engineering

Decorators are used extensively in Python frameworks and libraries.

For example, FastAPI uses decorator syntax to register API routes.

```python
@app.get("/health")
def health_check():
    return {"status": "healthy"}
```

The `@app.get("/health")` decorator registers the function as a route handler.

Other common applications include:

- API route registration.
- Logging and monitoring.
- Caching expensive computations.
- Authentication and authorization.
- Retry mechanisms for API calls.
- Function validation.

---

## 13. Assignments Completed

The following assignments were covered in `practice.py`:

1. **LEGB Scope:** Understanding local, enclosing and global variable behaviour.
2. **Global vs Nonlocal:** Modifying variables in different scopes.
3. **Closures:** Creating multiplier functions that remember their configuration.
4. **Logging Decorator:** Logging function execution while preserving arguments and return values.
5. **Execution Timer:** Measuring function execution time using `time.perf_counter()`.
6. **AI Prompt Validation:** Validating prompts before passing them to an AI response function.

---

## 14. Key Takeaways

- Python follows the LEGB rule to resolve variable names.
- `global` modifies module-level variables.
- `nonlocal` modifies variables from an enclosing function.
- Closures retain access to enclosing variables.
- Functions are first-class objects in Python.
- Higher-order functions accept or return other functions.
- Decorators wrap functions to add reusable behaviour.
- `*args` and `**kwargs` make decorators flexible.
- `functools.wraps` preserves function metadata.
- Decorators are commonly used in backend frameworks and AI applications.

---

## 15. Next Learning Topics

**Day 10 — Object-Oriented Programming in Python**

Planned topics:

- Classes and objects.
- Constructors and `self`.
- Instance attributes and class attributes.
- Instance, class and static methods.
- Inheritance and polymorphism.
- Encapsulation and abstraction.
- Composition vs inheritance.
- Magic methods and operator overloading.
- Properties and `@property`.
- Practical OOP implementation.

**Goal:** Understand how Python applications structure reusable and maintainable code, particularly when building larger AI applications.