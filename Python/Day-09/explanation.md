# Day 09 — Object-Oriented Programming (OOP) in Python

## 1. Introduction to OOP

Object-Oriented Programming is a programming paradigm in which we organize code around objects.

An object combines:
- **Attributes:** Data or properties.
- **Methods:** Functions that define behaviour.

A class is a blueprint used to create objects.

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print(self.name, self.salary)


employee1 = Employee("Akshat", 50000)
employee1.display_details()
```

Here:
- `Employee` is the class.
- `employee1` is an object.
- `name` and `salary` are instance attributes.
- `display_details()` is an instance method.
- `self` refers to the current instance.

## 2. `__init__()` and `__new__()`

Python provides two important methods involved in object creation.

- `__new__()` creates and returns a new instance.
- `__init__()` initializes an already-created instance.

Most application code only needs `__init__()`.

```python
class Employee:
    def __init__(self, name):
        self.name = name
```

## 3. Instance Attributes vs Class Attributes

### Instance attributes

Instance attributes belong to individual objects. Each object can have different values.

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
```

### Class attributes

Class attributes belong to the class and are shared by its instances unless shadowed by an instance attribute.

```python
class Employee:
    company = "Complynz"

    def __init__(self, name):
        self.name = name
```

Use class attributes for shared information and instance attributes for object-specific information.

### Mutable class attribute trap

Avoid using mutable objects such as lists or dictionaries as class attributes when each instance should have independent data.

```python
class Employee:
    skills = []

e1 = Employee()
e2 = Employee()

e1.skills.append("Python")

print(e2.skills)  # ['Python']
```

Both instances refer to the same class-level list.

## 4. Types of Methods

### Instance methods

Receive `self` and operate on instance data.

```python
def display(self):
    print(self.name)
```

### Class methods

Receive `cls` and operate on class-level data. They use `@classmethod`.

```python
class Employee:
    company = "Complynz"

    @classmethod
    def change_company(cls, name):
        cls.company = name
```

Class methods are also useful as alternative constructors.

### Static methods

Do not automatically receive `self` or `cls`. They are utility functions logically related to a class.

```python
class Employee:
    @staticmethod
    def is_valid_salary(salary):
        return salary > 0
```

## 5. Inheritance

Inheritance allows a child class to reuse and extend the functionality of a parent class.

```python
class Employee:
    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)


class Developer(Employee):
    def __init__(self, name, language):
        super().__init__(name)
        self.language = language
```

`super()` allows a child class to access the next implementation in the method resolution order (MRO).

### Method overriding

A child class can provide its own implementation of an inherited method.

```python
class Developer(Employee):
    def display(self):
        print(f"Developer: {self.name}")
```

### Method Resolution Order (MRO)

MRO determines the order in which Python searches classes for methods, particularly in multiple inheritance.

```python
print(Developer.mro())
```

## 6. Polymorphism and Duck Typing

Polymorphism means different objects can respond to the same method call in their own way.

Python commonly supports this through duck typing.

```python
class PDFDocument:
    def extract_text(self):
        return "PDF content"


class WordDocument:
    def extract_text(self):
        return "Word content"


def process_document(document):
    return document.extract_text()
```

`process_document()` does not need to know the exact class. It only needs an object that supports `extract_text()`.

This is useful when processing different document types in an AI pipeline.

## 7. Encapsulation

Encapsulation means keeping data and related behaviour together while controlling how internal data is accessed or modified.

Python uses naming conventions:

- `name`: Public attribute.
- `_name`: Internal or protected-by-convention attribute.
- `__name`: Name-mangled attribute.

Double underscores do not provide true security or strict private access. They mainly trigger name mangling.

## 8. Abstraction

Abstraction defines what a class must do without requiring every implementation to work the same way.

Python supports abstract classes through the `abc` module.

```python
from abc import ABC, abstractmethod

class LLMProvider(ABC):

    @abstractmethod
    def generate(self, prompt):
        pass


class OpenAIProvider(LLMProvider):

    def generate(self, prompt):
        return "OpenAI response"
```

An abstract class with unimplemented abstract methods cannot be instantiated.

A concrete child class must implement those methods before it can be instantiated.

This is useful for defining common interfaces for multiple LLM providers.

## 9. Composition vs Inheritance

### Inheritance

Represents an "is-a" relationship.

For example, a Developer is an Employee.

### Composition

Represents a "has-a" relationship. One object uses or contains other objects to provide functionality.

For example, an AI application has an LLM client and a database.

Composition often provides more flexibility than deep inheritance hierarchies.

## 10. Dependency Injection

Dependency injection means an object receives the dependencies it needs instead of creating them internally.

```python
class LLMClient:
    def __init__(self, provider):
        self.provider = provider

    def ask(self, prompt):
        return self.provider.generate(prompt)
```

We can inject different providers:

```python
client = LLMClient(OpenAIProvider())
```

Or:

```python
client = LLMClient(GeminiProvider())
```

Benefits:
- Loose coupling.
- Easier testing with mock dependencies.
- Easier provider replacement.
- Better maintainability.

## 11. Magic Methods (Dunder Methods)

Magic methods are special methods surrounded by double underscores. They allow objects to work with Python's built-in operations.

Common examples:

| Method | Purpose |
|---|---|
| `__init__` | Initialize an object |
| `__str__` | Human-readable string representation |
| `__repr__` | Developer-oriented representation |
| `__len__` | Behaviour of `len()` |
| `__eq__` | Behaviour of `==` |
| `__add__` | Behaviour of `+` |
| `__call__` | Allows an object to be called like a function |

Example:

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(
            self.x + other.x,
            self.y + other.y
        )

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
```

When implementing comparison or arithmetic methods, return `NotImplemented` for unsupported operand types where appropriate.

## 12. Properties

Properties allow controlled attribute access using getter and setter methods.

```python
class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("Balance cannot be negative")

        self._balance = value
```

Usage:

```python
account = BankAccount(1000)

print(account.balance)
account.balance = 2000
```

This provides validation without exposing the internal implementation directly.

## 13. Dataclasses

Dataclasses reduce boilerplate when creating classes primarily intended to store data.

```python
from dataclasses import dataclass, field

@dataclass
class Document:
    document_id: int
    filename: str
    content: str
    metadata: dict = field(default_factory=dict)
```

Python automatically generates useful methods such as `__init__()` and `__repr__()`.

### Why `default_factory` matters

Never use a shared mutable default when each object should have independent data.

```python
metadata: dict = field(default_factory=dict)
```

This creates a new dictionary for each instance.

## 14. `==` vs `is`

- `==` compares values.
- `is` compares object identity.

```python
a = [1, 2]
b = [1, 2]
c = a

print(a == b)  # True
print(a is b)  # False

print(a == c)  # True
print(a is c)  # True
```

Use `is None` for checking whether a value is `None`.

## 15. Java vs Python OOP

| Concept | Java | Python |
|---|---|---|
| Class declaration | `class Employee {}` | `class Employee:` |
| Constructor | Class-name constructor | `__init__()` |
| Current object | `this` | `self` |
| Static method | `static` | `@staticmethod` |
| Class-level method | Static methods are common | `@classmethod` |
| Inheritance | `extends` | `class Child(Parent)` |
| Abstract class | `abstract class` | `ABC` |
| Interface | `interface` | Often ABCs or protocols |
| Data classes | Records / POJOs | `@dataclass` |

Python supports multiple inheritance, dynamic typing, and duck typing, making its object model more flexible in several areas.

## 16. Why OOP Matters in AI Engineering

OOP helps organize larger AI applications into reusable components.

Examples:
- LLM provider abstraction.
- Embedding model interfaces.
- Document loaders and processors.
- Vector database clients.
- RAG pipelines.
- API service classes.
- Configuration and data models.

A well-designed application can switch its LLM provider, document loader, or database implementation without rewriting the entire application.

## Day 09 — Key Takeaways

1. Classes are blueprints; objects are instances.
2. Instance attributes belong to individual objects.
3. Class attributes are shared unless shadowed.
4. Use inheritance for suitable "is-a" relationships.
5. Use composition for "has-a" relationships.
6. Dependency injection reduces tight coupling.
7. Abstract classes define contracts.
8. Duck typing enables flexible polymorphism.
9. Magic methods customize object behaviour.
10. Dataclasses simplify data-oriented classes.
11. `==` compares values, while `is` compares identity.
12. `field(default_factory=...)` creates independent mutable defaults.

## Day 09 Status

**Conceptual checkpoint: Passed**

Topics covered:
- OOP fundamentals
- Attributes and methods
- Inheritance and polymorphism
- Encapsulation and abstraction
- Composition and dependency injection
- Magic methods and properties
- Dataclasses
- Object identity

Next: **Day 10 — Modules, Packages, Imports, Virtual Environments and pip.**