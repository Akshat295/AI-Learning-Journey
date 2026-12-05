# Day 05 — Strings and Python Collections

## Overview

Today we covered Python's most commonly used data structures and learned how to manipulate and process collections of data.

### Topics Covered

1. Strings
2. Lists
3. Tuples
4. Sets
5. Dictionaries
6. Python Comprehensions

---

# 1. Strings in Python

A string is a sequence of characters enclosed in single, double, or triple quotes.

```python
name = "Akshat"
company = 'Complynz'
message = """Learning Python
for AI Engineering"""
```

Unlike Java, Python doesn't have a separate `char` data type. A single character is also a string.

```python
character = "A"
print(type(character))  # <class 'str'>
```

## 1.1 String Indexing

Every character in a string has an index.

Python supports both positive and negative indexing.

```python
language = "PYTHON"

print(language[0])   # P
print(language[1])   # Y
print(language[-1])  # N
print(language[-2])  # O
```

- Positive indexing starts from `0`.
- Negative indexing starts from `-1`, representing the last character.

## 1.2 String Slicing

Slicing extracts a portion of a string.

Syntax:

```python
string[start:stop:step]
```

The stop index is excluded.

```python
language = "PYTHON"

print(language[0:3])   # PYT
print(language[2:5])   # THO
print(language[:4])    # PYTH
print(language[2:])    # THON
print(language[::-1])  # NOHTYP
print(language[::2])   # PTO
```

## 1.3 String Immutability

Strings in Python are immutable.

This means that individual characters cannot be modified after a string is created.

```python
name = "Akshat"

# name[0] = "R"  # TypeError
```

Instead, we create a new string.

```python
name = "Akshat"
name = "R" + name[1:]

print(name)  # Rkshat
```

**Important:** String methods generally return new strings instead of modifying the original string.

## 1.4 Important String Methods

| Method | Purpose |
|---|---|
| `upper()` | Converts to uppercase |
| `lower()` | Converts to lowercase |
| `title()` | Capitalizes each word |
| `strip()` | Removes leading and trailing whitespace |
| `replace()` | Replaces a substring |
| `split()` | Splits a string into a list |
| `find()` | Finds the position of a substring |
| `count()` | Counts substring occurrences |
| `startswith()` | Checks the starting characters |
| `endswith()` | Checks the ending characters |
| `isdigit()` | Checks whether all characters are digits |
| `isalpha()` | Checks whether all characters are letters |
| `join()` | Joins strings using a separator |

Example:

```python
text = "  learning python for AI  "

print(text.upper())
print(text.lower())
print(text.title())
print(text.strip())
print(text.split())
print(text.replace("python", "AI"))
```

### Method Chaining

Multiple string methods can be combined.

```python
name = "    akshat johri    "

name = name.strip().title()

print(name)  # Akshat Johri
```

## 1.5 String Formatting

Python provides f-strings for convenient string formatting.

```python
name = "Akshat"
age = 21

print(f"My name is {name} and I am {age} years old.")
```

Expressions can also be evaluated inside f-strings.

```python
a = 10
b = 20

print(f"Sum = {a + b}")
```

---

# 2. Lists in Python

A list is an ordered and mutable collection of elements.

Lists can contain different data types and duplicate values.

```python
skills = ["Python", "Java", "JavaScript", "SQL"]

print(skills)
print(skills[0])
print(skills[-1])
print(len(skills))
```

## 2.1 List Mutability

Unlike strings, lists are mutable.

This means we can modify their elements after creation.

```python
skills = ["Python", "Java", "SQL"]

skills[1] = "JavaScript"

print(skills)
```

Output:

```text
['Python', 'JavaScript', 'SQL']
```

## 2.2 Adding Elements

### append()

Adds one element at the end of a list.

```python
skills = ["Python", "Java"]

skills.append("SQL")

print(skills)
```

### extend()

Adds elements from an iterable individually.

```python
skills = ["Python", "Java"]

skills.extend(["C", "C++"])

print(skills)
```

### insert()

Inserts an element at a specified index.

```python
skills = ["Python", "Java"]

skills.insert(1, "JavaScript")

print(skills)
```

## 2.3 Removing Elements

| Method | Purpose |
|---|---|
| `remove()` | Removes the first matching value |
| `pop()` | Removes and returns an element |
| `clear()` | Removes all elements |

Examples:

```python
numbers = [10, 20, 30, 40]

numbers.remove(20)
numbers.pop(1)

print(numbers)
```

## 2.4 Other Important List Methods

| Method | Purpose |
|---|---|
| `sort()` | Sorts the original list |
| `reverse()` | Reverses the original list |
| `index()` | Returns the index of an element |
| `count()` | Counts occurrences |
| `copy()` | Creates a shallow copy |

## 2.5 sorted() vs sort()

An important difference:

### sorted()

Returns a new sorted list without modifying the original list.

```python
numbers = [30, 10, 20]

sorted_numbers = sorted(numbers)

print(sorted_numbers)  # [10, 20, 30]
print(numbers)         # [30, 10, 20]
```

### sort()

Modifies the original list.

```python
numbers = [30, 10, 20]

numbers.sort()

print(numbers)  # [10, 20, 30]
```

## 2.6 List Slicing

List slicing works similarly to string slicing.

```python
numbers = [10, 20, 30, 40, 50, 60]

print(numbers[0:3])
print(numbers[2:])
print(numbers[::-1])
```

## 2.7 Nested Lists

A list can contain other lists.

```python
students = [
    ["Akshat", 90],
    ["Srishti", 100],
    ["Jay", 90]
]

print(students[0][0])  # Akshat
print(students[1][1])  # 100
```

Nested lists are useful for representing tabular or grouped data.

## 2.8 List References and Copying

When we assign one list variable to another, Python does not create a new list.

```python
a = [10, 20, 30]
b = a

b.append(40)

print(a)  # [10, 20, 30, 40]
print(b)  # [10, 20, 30, 40]
```

Both variables refer to the same list object.

To create a shallow copy:

```python
a = [10, 20, 30]
b = a.copy()

b.append(40)

print(a)  # [10, 20, 30]
print(b)  # [10, 20, 30, 40]
```

Shallow and deep copying will be explored in detail in a dedicated session.

---

# 3. Tuples in Python

A tuple is an ordered and immutable collection.

```python
student = ("Akshat", 21, 8.46, "CSE")

print(student)
print(student[0])
print(student[-1])
print(type(student))
```

## 3.1 List vs Tuple

| Feature | List | Tuple |
|---|---|---|
| Syntax | `[ ]` | `( )` |
| Ordered | Yes | Yes |
| Mutable | Yes | No |
| Duplicates | Allowed | Allowed |
| Indexing | Supported | Supported |

Lists are suitable for data that changes, whereas tuples are useful for fixed collections.

## 3.2 Single-Element Tuple

A comma is required to create a single-element tuple.

```python
a = (10)
b = (10,)

print(type(a))  # int
print(type(b))  # tuple
```

## 3.3 Tuple Packing and Unpacking

Packing means placing multiple values into a tuple.

```python
student = "Akshat", 21, "CSE"
```

Unpacking means assigning tuple elements to separate variables.

```python
student = ("Akshat", 21, "CSE")

name, age, branch = student

print(name)
print(age)
print(branch)
```

## 3.4 Extended Unpacking

The `*` operator can collect multiple remaining values.

```python
numbers = (10, 20, 30, 40, 50)

first, *middle, last = numbers

print(first)   # 10
print(middle)  # [20, 30, 40]
print(last)    # 50
```

---

# 4. Sets in Python

A set is an unordered collection of unique elements.

```python
numbers = {10, 20, 30, 20, 10}

print(numbers)
```

Output may be:

```text
{10, 20, 30}
```

Duplicate elements are automatically removed.

## 4.1 Important Set Properties

- Sets contain unique elements.
- Sets do not support indexing.
- Sets are mutable.
- Set elements must be hashable.
- Sets are useful for membership checks and removing duplicates.

```python
skills = {"Python", "Java", "Python", "SQL"}

print(len(skills))
print("Python" in skills)
```

## 4.2 Adding and Removing Elements

```python
skills = {"Python", "Java"}

skills.add("SQL")
skills.update(["C", "C++"])

skills.remove("Java")
skills.discard("Ruby")

print(skills)
```

Important methods:

| Method | Purpose |
|---|---|
| `add()` | Adds one element |
| `update()` | Adds multiple elements |
| `remove()` | Removes an element; raises an error if absent |
| `discard()` | Removes an element if present |
| `pop()` | Removes and returns an arbitrary element |
| `clear()` | Removes all elements |

## 4.3 Set Operations

Consider:

```python
developer1 = {"Python", "Java", "SQL", "Docker"}
developer2 = {"Python", "JavaScript", "SQL", "AWS"}
```

### Union

Returns all unique elements from both sets.

```python
print(developer1.union(developer2))
print(developer1 | developer2)
```

### Intersection

Returns common elements.

```python
print(developer1.intersection(developer2))
print(developer1 & developer2)
```

### Difference

Returns elements present in the first set but not the second.

```python
print(developer1.difference(developer2))
print(developer1 - developer2)
```

### Symmetric Difference

Returns elements present in either set, but not both.

```python
print(developer1.symmetric_difference(developer2))
print(developer1 ^ developer2)
```

### Practical Applications

Sets are useful for:

- Removing duplicate records.
- Finding unique categories.
- Comparing datasets.
- Checking membership.
- Identifying common and different elements.

---

# 5. Dictionaries in Python

A dictionary stores information as key-value pairs.

It is similar to Java's `HashMap` and JavaScript objects or `Map` collections.

```python
student = {
    "name": "Akshat",
    "age": 21,
    "branch": "CSE",
    "cgpa": 8.46
}

print(student["name"])
print(student["age"])
```

## 5.1 Adding and Updating Values

```python
student["city"] = "Noida"  # Add
student["age"] = 22        # Update

print(student)
```

## 5.2 Accessing Values Safely

Accessing a missing key using square brackets raises a `KeyError`.

```python
# print(student["salary"])  # KeyError
```

The `get()` method provides a safer alternative.

```python
print(student.get("salary"))
print(student.get("salary", 0))
```

If the key doesn't exist, `get()` returns `None` or the specified default value.

## 5.3 Removing Elements

```python
student.pop("age")

del student["branch"]

print(student)
```

## 5.4 Dictionary Methods

| Method | Purpose |
|---|---|
| `keys()` | Returns dictionary keys |
| `values()` | Returns dictionary values |
| `items()` | Returns key-value pairs |
| `get()` | Safely accesses a value |
| `update()` | Updates dictionary entries |
| `pop()` | Removes a specified key |
| `clear()` | Removes all entries |

## 5.5 Iterating Through Dictionaries

By default, iterating over a dictionary gives its keys.

```python
student = {
    "name": "Akshat",
    "age": 21,
    "branch": "CSE"
}

for key in student:
    print(key)
```

To access both keys and values, use `items()`.

```python
for key, value in student.items():
    print(key, ":", value)
```

## 5.6 Nested Dictionaries

Dictionaries can contain other dictionaries.

```python
employees = {
    "emp1": {
        "name": "Akshat",
        "role": "Developer"
    },
    "emp2": {
        "name": "Rahul",
        "role": "Tester"
    }
}

print(employees["emp1"]["role"])
```

Nested dictionaries are particularly useful when processing JSON data and API responses.

---

# 6. Python Comprehensions

Comprehensions provide a concise way to create collections.

They are commonly used in data processing and transformation.

## 6.1 List Comprehension

Traditional approach:

```python
squares = []

for i in range(1, 6):
    squares.append(i * i)

print(squares)
```

Using list comprehension:

```python
squares = [i * i for i in range(1, 6)]

print(squares)
```

Syntax:

```python
[expression for item in iterable]
```

## 6.2 List Comprehension with Conditions

```python
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers = [n for n in numbers if n % 2 == 0]

print(even_numbers)
```

## 6.3 Dictionary Comprehension

```python
numbers = [1, 2, 3, 4, 5]

squares = {n: n * n for n in numbers}

print(squares)
```

Output:

```python
{
    1: 1,
    2: 4,
    3: 9,
    4: 16,
    5: 25
}
```

## 6.4 Set Comprehension

```python
numbers = [1, 2, 2, 3, 3, 4, 5]

unique_squares = {n * n for n in numbers}

print(unique_squares)
```

Sets automatically remove duplicate values.

## 6.5 Generator Expression — Introduction

```python
squares = (n * n for n in range(1, 6))

print(squares)
```

Unlike a list comprehension, this creates a generator object instead of immediately creating a list.

Generators produce values when requested and are useful for memory-efficient processing.

We will study generators in a dedicated session.

---

# 7. Important Python Concepts Learned

| Concept | Key takeaway |
|---|---|
| String immutability | Individual characters cannot be changed |
| List mutability | Elements can be modified |
| `append()` vs `extend()` | Adds one element vs adds iterable elements |
| `sorted()` vs `sort()` | Returns a new sorted list vs modifies original |
| List references | Assignment doesn't automatically create a copy |
| Tuple immutability | Tuples cannot be modified after creation |
| Tuple unpacking | Assigns collection elements to variables |
| Sets | Store unique hashable elements |
| Set operations | Union, intersection, difference, symmetric difference |
| Dictionaries | Store key-value pairs |
| `.items()` | Iterates over key-value pairs |
| Comprehensions | Concise collection creation |

---

# 8. Day-05 Assignments

The following practical assignments were completed or implemented during this session.

### Assignment 1 — String Processing

- Count words in a sentence.
- Convert the sentence to uppercase.
- Reverse the sentence.
- Count occurrences of a complete word.

### Assignment 2 — List Processing

- Remove duplicates.
- Find the second-largest unique number.
- Create a list of even numbers using comprehension.

### Assignment 3 — Tuple

- Create a tuple of five numbers.
- Unpack the first, last, and middle elements.

### Assignment 4 — Sets

- Find students learning both Python and Java.
- Find students learning only Python.
- Find all unique students.

### Assignment 5 — Dictionaries

- Create a nested dictionary for three employees.
- Store employee name, age, and role.
- Iterate through employee records using `.items()`.

### Assignment 6 — Comprehensions

- Generate a list of squares.
- Generate a list of even numbers.
- Create a dictionary mapping numbers to cubes.
- Create a set of numbers divisible by three.

---

# 9. Key Takeaways

1. Python has several built-in collection types, each designed for different requirements.
2. Lists are useful for ordered, changeable data.
3. Tuples are useful for ordered, fixed data.
4. Sets are useful when uniqueness matters.
5. Dictionaries are useful for structured key-value data.
6. Comprehensions make collection transformations concise.
7. Understanding mutability and object references is essential for writing reliable Python code.

## Next Session — Day 06

**Mutability, Object References, Shallow Copy and Deep Copy**

We will explore how Python variables refer to objects in memory, how modifications affect shared objects, and how copying works with nested collections.

These concepts are important before moving into advanced Python, data processing, and AI application development.