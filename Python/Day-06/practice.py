# # assignment-01

# def addition(num1, num2):
#     return num1+num2 

# def subtraction(num1, num2):
#     return num1-num2 

# def multiplication(num1, num2):
#     return num1*num2 

# def division(num1, num2):
#     if num2 != 0 :
#         return num1/num2 
    
#     return "Infinity"


# num1 = int(input("Enter first number : "))
# num2 = int(input("Enter second number : "))

# print("Addition : " , addition(num1,num2))
# print("Subtraction : " , subtraction(num1,num2))
# print("Multiplication : " , multiplication(num1,num2))
# print("Division : " , division(num1,num2))


# # assignment-02

# def gradeChecker(marks) :
#     if marks < 0 or marks > 100 :
#         return "Enter valid marks."

#     if marks > 0 and marks < 40:
#         return "Grade D"

#     elif marks > 40 and marks < 65:
#         return "Grade C"

#     elif marks > 65 and marks < 80 :
#         return "Grade B"

#     else:
#         return "Grade A"


# marks = int(input("Enter marks of student : "))

# print("Grade of student : " , gradeChecker(marks))

# assignment-03

# def findAvg(*args):
#     if not args:
#         return 0
#     return sum(args) / len(args)

# print("Average : ", findAvg(10,20,30))
# print("Average : ", findAvg(10,20,30,40,13))

# assignment-04


# def display_profile(**kwargs):
#     print(kwargs)

# display_profile(
#     name="Akshat",
#     age=21,
#     role="Software Developer"
# )


# # assignment-05

# def add_item(item, items=None):
#     if items is None:
#         items = []

#     items.append(item)
#     return items

# print(add_item("Python"))
# print(add_item("Java"))
# print(add_item("AI"))

# # assignment-06

def documentProcessor(document):
    clean_text = " ".join(document.split())
    clean_text = clean_text.lower()
    return clean_text

document = input("Enter the document : ")

print("Cleaned text : " , documentProcessor(document))