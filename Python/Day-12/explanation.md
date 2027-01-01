# Day 12 — Exception Handling, Custom Exceptions & Logging

## Overview

This module focuses on handling errors and building reliable Python applications.

The goal is to understand how Python applications respond to unexpected situations, how to create meaningful custom exceptions, and how to record application events using logging.

## Topics Covered

1. Basic exception handling
2. `try`, `except`, `else`, and `finally`
3. Built-in exceptions
4. Raising exceptions using `raise`
5. Creating custom exception classes
6. Exception inheritance
7. Exception chaining using `raise ... from error`
8. Logging and logging levels
9. Debugging applications
10. Practical AI application error handling

## Assignments

### Assignment 1 — Basic Exception Handling
Created a calculator that handles:
- Invalid numeric inputs
- Division by zero
- Unsupported mathematical operations

### Assignment 2 — Multiple Exceptions
Handled `IndexError` and `KeyError` separately while accessing lists and dictionaries.

### Assignment 3 — Raising Exceptions
Created `validate_age()` to validate age and raise:
- `TypeError` for invalid data types
- `ValueError` for negative ages

### Assignment 4 — Custom Exceptions
Created application-specific exceptions:
- `AIApplicationError`
- `InvalidPromptError`
- `PromptTooLongError`

Implemented prompt validation using custom exceptions.

### Assignment 5 — Exception Chaining
Created `InvalidInputError` and used:

`raise InvalidInputError(...) from error`

This preserves the original exception as the cause of the new exception.

### Assignment 6 — Logging
Implemented Python logging with:
- DEBUG
- INFO
- WARNING
- ERROR
- CRITICAL

Logs are stored in `app.log`.

### Assignment 7 — Mini AI Application
Built a simulated AI prompt-processing application featuring:
- Prompt validation
- Custom exception handling
- Logging of successful requests
- Logging of failed requests
- Simulated AI responses

## Important Concepts

### Exception Handling

| Keyword | Purpose |
|---|---|
| `try` | Contains potentially failing code |
| `except` | Handles exceptions |
| `else` | Runs when no exception occurs |
| `finally` | Runs regardless of success or failure |
| `raise` | Manually raises an exception |

### Built-in Exceptions

- `ValueError`
- `TypeError`
- `ZeroDivisionError`
- `IndexError`
- `KeyError`
- `FileNotFoundError`
- `AttributeError`

### Custom Exceptions

Custom exceptions allow applications to represent specific business or application errors instead of relying only on generic built-in exceptions.

### Exception Chaining

Using `raise ... from error` preserves the original exception and makes debugging easier.

### Logging Levels

| Level | Purpose |
|---|---|
| DEBUG | Detailed debugging information |
| INFO | Normal application events |
| WARNING | Unexpected situations |
| ERROR | Failed operations |
| CRITICAL | Serious application failures |

## Running the Project

Navigate to the Day-12 directory and execute:

```bash
python practice.py
```

The program will execute all seven assignments.

The `app.log` file will be generated automatically in the same directory.

## Real-World AI Engineering Applications

Exception handling and logging are important when building:

- LLM API integrations
- AI chatbots
- RAG pipelines
- Document-processing systems
- Backend APIs
- Database-connected applications
- Production AI agents

For example, an AI application should distinguish between an invalid prompt, a provider failure, and a rate-limit error rather than treating every failure identically.

## Key Takeaways

- Exceptions prevent unexpected failures from silently breaking application workflows.
- Custom exceptions make application errors more meaningful.
- Exception chaining preserves the original cause of an error.
- Logging provides visibility into application behaviour.
- Production applications need structured error handling and useful logs.

**Next Module:** Day 14 — Iterators, Iterables and Generators