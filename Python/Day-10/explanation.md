# Day 10 — Modules, Packages, Imports, Virtual Environments and pip

## 1. Introduction

As Python applications grow, writing all code inside a single file becomes difficult to maintain.

Real-world applications, especially AI applications, contain multiple components such as:
- LLM integrations
- Document processing
- Embedding generation
- Database connections
- API endpoints
- Configuration management

Python provides modules, packages, imports and virtual environments to organize and manage these components.

## 2. Modules

A module is a single Python file (`.py`) containing reusable code such as functions, classes and variables.

Example project:

```text
Day-10/
├── practice.py
└── calculator.py
```

Inside `calculator.py`:

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
```

Importing the module:

```python
import calculator

print(calculator.add(10, 20))
```

### Different import methods

**Import the complete module:**

```python
import calculator
calculator.add(10, 20)
```

**Import specific functions:**

```python
from calculator import add, subtract
```

**Import using an alias:**

```python
import calculator as calc
calc.add(10, 20)
```

**Import everything:**

```python
from calculator import *
```

Wildcard imports are generally discouraged because they can create naming conflicts and make code harder to understand.

## 3. Built-in Modules

Python provides several built-in modules that offer ready-to-use functionality.

| Module | Purpose |
|---|---|
| `math` | Mathematical operations |
| `random` | Random number generation |
| `datetime` | Date and time operations |
| `os` | Operating-system interactions |
| `sys` | Python runtime information |
| `json` | JSON serialization and deserialization |
| `collections` | Specialized data structures |
| `re` | Regular expressions |
| `pathlib` | Filesystem path handling |
| `logging` | Application logging |

Example:

```python
import math
import random
from datetime import datetime, date

print(math.sqrt(25))
print(math.factorial(5))

print(random.randint(1, 100))

now = datetime.now()
today = date.today()

print(now)
print(today)

formatted = now.strftime("%d-%m-%Y %I:%M %p")
print(formatted)
```

## 4. `if __name__ == "__main__"`

This pattern ensures that certain code executes only when a Python file is run directly, rather than when it is imported.

```python
def greet():
    print("Hello!")

def main():
    greet()

if __name__ == "__main__":
    main()
```

When running:

```bash
python practice.py
```

Python sets:

```python
__name__ = "__main__"
```

When the same file is imported into another module, `__name__` contains the module's name instead.

### Why is this useful?

- Prevents unwanted execution during imports.
- Separates reusable functions from execution logic.
- Makes testing and project organization easier.

## 5. Packages

A package organizes related Python modules into directories.

Example:

```text
Day-10/
│
├── practice.py
│
└── utils/
    ├── __init__.py
    ├── calculator.py
    └── text_utils.py
```

Importing a module from the package:

```python
from utils import text_utils as tu

print(tu.clean_text("  HELLO   WORLD "))
```

Here:
- `utils` is the package.
- `text_utils.py` is the module.
- `tu` is the alias.

### What is `__init__.py`?

It is traditionally used to mark a directory as a regular Python package.

It can also contain initialization code or expose selected package-level imports.

Modern Python supports namespace packages without `__init__.py`, but explicit package initialization is useful when learning project organization.

## 6. Absolute and Relative Imports

### Absolute import

```python
from services.llm import LLMClient
```

This identifies the module using its package path.

### Relative import

```python
from .llm import LLMClient
```

The dot represents the current package.

Absolute imports are often easier to understand in application code, while relative imports are useful within packages.

## 7. Virtual Environments

A virtual environment creates an isolated Python environment for an individual project.

Imagine:
- Project A requires NumPy 1.x.
- Project B requires NumPy 2.x.

Installing incompatible dependencies globally can create conflicts.

Virtual environments allow each project to manage its dependencies independently.

### Create a virtual environment

```bash
python -m venv .venv
```

### Activate on Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### Activate on macOS/Linux

```bash
source .venv/bin/activate
```

### Deactivate

```bash
deactivate
```

The `.venv` directory contains the isolated environment and installed packages.

It should generally not be committed to Git.

## 8. pip — Python Package Installer

`pip` is used to install and manage third-party Python packages.

Examples of useful packages for AI Engineering:

| Package | Purpose |
|---|---|
| NumPy | Numerical computing |
| Pandas | Data analysis |
| Requests | HTTP requests |
| FastAPI | API development |
| Pydantic | Data validation |
| PyTorch | Deep learning |
| Transformers | Pretrained transformer models |

### Install a package

```bash
python -m pip install numpy
```

### List installed packages

```bash
python -m pip list
```

### Show package information

```bash
python -m pip show numpy
```

### Uninstall a package

```bash
python -m pip uninstall numpy
```

Using `python -m pip` helps ensure pip is associated with the Python interpreter you intend to use.

## 9. requirements.txt

`requirements.txt` records package dependencies and their versions.

Generate it using:

```bash
python -m pip freeze > requirements.txt
```

Example:

```text
numpy==2.2.0
pandas==2.2.3
requests==2.32.3
```

Install all dependencies:

```bash
python -m pip install -r requirements.txt
```

This helps other developers recreate the project's dependency environment.

**Important:** `pip freeze` captures installed packages and versions, including transitive dependencies. It does not necessarily represent only the packages directly requested by your application.

## 10. Organizing an AI Engineering Project

A typical AI application may use a structure like this:

```text
ai_application/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── llm_service.py
│   │   └── embedding_service.py
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   └── text_cleaner.py
│   │
│   └── config/
│       ├── __init__.py
│       └── settings.py
│
├── tests/
├── .venv/
├── .gitignore
└── requirements.txt
```

This separation improves:
- Maintainability
- Reusability
- Testing
- Debugging
- Collaboration

## 11. Important Commands

| Command | Purpose |
|---|---|
| `python -m venv .venv` | Create virtual environment |
| `python -m pip install numpy` | Install package |
| `python -m pip list` | List installed packages |
| `python -m pip show numpy` | Show package details |
| `python -m pip freeze` | List installed packages with versions |
| `python -m pip freeze > requirements.txt` | Save dependencies |
| `python -m pip install -r requirements.txt` | Install dependencies |
| `deactivate` | Exit virtual environment |

## 12. Day 10 — Key Takeaways

1. A module is a Python file containing reusable code.
2. A package organizes related modules.
3. Imports allow code reuse across files.
4. `__name__ == "__main__"` separates direct execution from imports.
5. Built-in modules provide ready-to-use functionality.
6. Virtual environments isolate project dependencies.
7. `pip` installs and manages third-party packages.
8. `requirements.txt` records package dependencies and versions.
9. `.venv` should generally be excluded from Git.
10. Proper project organization makes AI applications easier to maintain.

## Day 10 Status

**Practical assignments: Completed by learner**

Topics covered:
- Modules and imports
- Built-in modules
- Main guard
- Packages
- Absolute and relative imports
- Virtual environments
- pip and requirements.txt
- AI project organization

Next: **Day 11 — File Handling, JSON, CSV, Paths and Serialization.**