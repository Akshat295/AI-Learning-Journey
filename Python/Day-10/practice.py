import calculator as calc
import math
import random
from datetime import datetime, date
from utils import text_utils as tu

# # a = int(input("Enter first number : "))
# # b = int(input("Enter second number : "))

# # addition = calc.add(a,b)
# # subtraction = calc.subtract(a,b)
# # multiplication = calc.multiplication(a,b)
# # division = calc.division(a,b)


# # print("Addition : ", addition)
# # print("Subtraction :", subtraction )
# # print("Multiplication : ", multiplication)
# # print("Division : ", division)


# # Assignment-2

# num = int(input("Enter a number : "))
# print("Sqaure root : ", math.sqrt(num))
# print("Factorial : ",math.factorial(num) )

# print("Random number : ", random.randint(1,100))


# now = datetime.now()
# print(now) 

# today = date.today()
# print(today)  

# formatted = now.strftime("%d-%m-%Y %I:%M %p")
# print(formatted) 

# # assignment 3

# def main():
#     print("Main is called")


# if __name__ == "__main__":
#     main()


# assignment 04

text = "My name    is Akshat    Johri     "

print("Cleaned text : ", tu.clean_text(text))
print("Word count : ", tu.count_words(text))
print("Text after removing extra spaces : ", tu.remove_extra_spaces(text))