from functools import reduce

# # assignment-01

# square = lambda n : n*n

# print(square(5))

# maximum = lambda x,y : x if x > y else y

# print(maximum(6,7))

# even = lambda n : n % 2 == 0 

# print(even(7))
# print(even(8))


# assignment-02

# numbers = [2, 4, 6, 8, 10]

# sqquares = map(lambda n : n*n, numbers)

# print(list(sqquares))

# cubes = map(lambda n : n*n*n, numbers)

# print(list(cubes))

# strings = map(lambda n : str(n), numbers)

# print(list(strings))


#assignment-03

# numbers = [12, 45, 7, 89, 23, 45, 2, 100, 60]

# even_numbers = filter(lambda n : n % 2 == 0 , numbers)
# print(list(even_numbers))

# greaterThanThirty = filter(lambda n : n > 30 , numbers)
# print(list(greaterThanThirty))

# divisible = filter(lambda n : n % 3 == 0 and n % 5 == 0 , numbers)
# print(list(divisible))

# assignment-04

# numbers = [1, 2, 3, 4]

# sum = reduce(lambda acc, x : x + acc, numbers)

# print(sum)

# product = reduce(lambda acc, x: acc * x, numbers)

# print(product) 

# largest = reduce(lambda a,b : a if a > b else b, numbers)

# print(largest) 

#assignment-05

def factorial(n):
    if n == 1:
        return 1

    return n * factorial(n-1)

print(factorial(5))

def printSum(n):
    if n == 1:
        return 1

    return n + printSum(n-1)

print(printSum(10))

def printCountDown(n):
    if n == 0:
        return 0

    print(n, " ")
    printCountDown(n-1)

printCountDown(10)


# assignment-06


def addition(a, b):
    return a + b


def subtraction(a, b):
    return a - b


def multiplication(a, b):
    return a * b


def calculate(num1, num2, operation):
    return operation(num1, num2)


print("Addition:", calculate(10, 5, addition))
print("Subtraction:", calculate(10, 5, subtraction))
print("Multiplication:", calculate(10, 5, multiplication))


# assignment-07


documents = [
    "  Python is amazing  ",
    "",
    "MACHINE LEARNING",
    "   AI Engineering   ",
    "Deep Learning is powerful"
]

# Step 1: Remove empty documents
valid_documents = filter(
    lambda text: bool(text.strip()),
    documents
)

# Step 2: Remove unnecessary whitespace and convert to lowercase
cleaned_documents = map(
    lambda text: " ".join(text.split()).lower(),
    valid_documents
)

# Step 3: Keep documents containing more than two words
final_documents = filter(
    lambda text: len(text.split()) > 2,
    cleaned_documents
)

# Convert iterator into a list
result = list(final_documents)

print(result)
