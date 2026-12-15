from functools import wraps
import time


# ASSIGNMENT 1 - LEGB SCOPE 

x = 100

def outer():
    x = 50

    def inner():
        x = 25
        print("Inner:", x)

    inner()
    print("Outer:", x)


outer()
print("Global:", x)


# Modifying enclosing variable using nonlocal

def outer_nonlocal():
    x = 50

    def inner():
        nonlocal x
        x = 25

    inner()
    print("Updated outer variable:", x)


outer_nonlocal()


# ==========================================
# ASSIGNMENT 2 - GLOBAL VS NONLOCAL
# ==========================================

# Using global

counter = 0

def increment_global():
    global counter
    counter += 1
    return counter


print("\nGlobal counter:")
print(increment_global())
print(increment_global())
print(increment_global())


# Using nonlocal

def counter_factory():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


increment_counter = counter_factory()

print("\nNonlocal counter:")
print(increment_counter())
print(increment_counter())
print(increment_counter())


# ==========================================
# ASSIGNMENT 3 - CLOSURES
# ==========================================

def create_multiplier(factor):

    def multiply(number):
        return number * factor

    return multiply


double = create_multiplier(2)
triple = create_multiplier(3)

print("\nClosure:")
print(double(10))
print(triple(10))


# ==========================================
# ASSIGNMENT 4 - LOGGING DECORATOR
# ==========================================

def log_function(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        print(f"Executing function: {func.__name__}")

        result = func(*args, **kwargs)

        print(f"Completed function: {func.__name__}")

        return result

    return wrapper


@log_function
def add(a, b):
    return a + b


@log_function
def greet(name, message="Hello"):
    return f"{message}, {name}!"


print("\nLogging decorator:")
print(add(10, 20))
print(greet("Akshat"))
print(greet("Akshat", message="Welcome"))


# ==========================================
# ASSIGNMENT 5 - EXECUTION TIMER DECORATOR
# ==========================================

def timer(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start_time = time.perf_counter()

        try:
            return func(*args, **kwargs)

        finally:
            end_time = time.perf_counter()

            execution_time = end_time - start_time

            print(
                f"{func.__name__} took "
                f"{execution_time:.4f} seconds"
            )

    return wrapper


@timer
def process_data():
    time.sleep(2)
    return "Data processed successfully"


print("\nExecution timer:")
result = process_data()
print(result)


# ==========================================
# ASSIGNMENT 6 - AI PROMPT VALIDATION
# ==========================================

def validate_prompt(func):

    @wraps(func)
    def wrapper(prompt, *args, **kwargs):

        if not isinstance(prompt, str) or not prompt.strip():
            return "Invalid prompt"

        return func(prompt, *args, **kwargs)

    return wrapper


@validate_prompt
def generate_response(prompt):
    return f"Generating response for: {prompt}"


print("\nPrompt validation:")
print(generate_response("Explain machine learning"))
print(generate_response(""))
print(generate_response("     "))
print(generate_response(123))
