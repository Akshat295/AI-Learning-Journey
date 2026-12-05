
# ==========================================
# DAY 05 - STRINGS AND PYTHON COLLECTIONS
# ==========================================


# Assignment 1 - String Processing

sentence = input("Enter a sentence: ")

# Count total words
word_count = len(sentence.split())
print("Total words:", word_count)

# Convert sentence to uppercase
print("Uppercase:", sentence.upper())

# Reverse the sentence
print("Reversed sentence:", sentence[::-1])

# Count occurrences of a complete word
word = input("Enter a word to search: ")
words = sentence.split()

print("Word occurrence:", words.count(word))


# ==========================================
# Assignment 2 - List Processing
# ==========================================

numbers = [10, 20, 30, 40, 50, 20, 10, 60]

# Remove duplicates
unique_numbers = set(numbers)
print("Unique numbers:", unique_numbers)

# Sort unique numbers
sorted_numbers = sorted(unique_numbers)
print("Sorted numbers:", sorted_numbers)

# Find second-largest unique number
if len(sorted_numbers) >= 2:
    print("Second largest:", sorted_numbers[-2])
else:
    print("Not enough unique numbers")

# Extract even numbers using list comprehension
even_numbers = [n for n in sorted_numbers if n % 2 == 0]
print("Even numbers:", even_numbers)


# ==========================================
# Assignment 3 - Tuple Unpacking
# ==========================================

numbers = (10, 20, 30, 40, 50)

first, *middle, last = numbers

print("First:", first)
print("Middle:", middle)
print("Last:", last)


# ==========================================
# Assignment 4 - Set Operations
# ==========================================

python_students = {"Akshat", "Rahul", "Jay", "Aman"}
java_students = {"Rahul", "Aman", "Karan", "Rohit"}

# Students learning both languages
print("Learning both:",
      python_students.intersection(java_students))

# Students learning only Python
print("Only Python:",
      python_students.difference(java_students))

# All unique students
print("All students:",
      python_students.union(java_students))


# ==========================================
# Assignment 5 - Nested Dictionary
# ==========================================

employee_data = {
    "emp1": {
        "name": "Akshat Johri",
        "age": 21,
        "role": "Software Developer"
    },

    "emp2": {
        "name": "Srishti",
        "age": 21,
        "role": "SAP Consultant"
    },

    "emp3": {
        "name": "Prayanshu Sharma",
        "age": 22,
        "role": "Software Developer"
    }
}

# Iterate through employee details
for employee_id, details in employee_data.items():

    print("\nEmployee ID:", employee_id)
    print("Name:", details["name"])
    print("Age:", details["age"])
    print("Role:", details["role"])
    print("-----------------------------")


# ==========================================
# Assignment 6 - Python Comprehensions
# ==========================================

numbers = range(1, 21)

# List of squares
squares = [n ** 2 for n in numbers]
print("Squares:", squares)

# List of even numbers
even_numbers = [n for n in numbers if n % 2 == 0]
print("Even numbers:", even_numbers)

# Dictionary mapping numbers to their cubes
cubes = {n: n ** 3 for n in numbers}
print("Cubes:", cubes)

# Set of numbers divisible by 3
divisible_by_three = {n for n in numbers if n % 3 == 0}
print("Divisible by 3:", divisible_by_three)
