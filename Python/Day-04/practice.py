# Assignment-01

n = int(input("Enter a number : "))
summ = 0

for i in range(1,n+1):
    print(i)
    summ += i
    print("Square of i : ", i*i)

print("Sum of n numbers : ", summ) 

# Assignment-02

m = int(input("Enter a number for table : "))

for i in range(1,11):
    print(m, " X ", i , " = ", m*i) 

# Assignment-03

for i in range(1,6):
    for j in range(1,i+1):
        print("*", end=" ")
    print()


# Assignment-04

x = int(input("Enter a number to check whether it is prime or not : "))

for i in range(2, x+1):
    if x % i == 0 and x != i:
        print(x, " is not a prime number.")
    elif x % i == 0 and x == i:
        print(x, " is a prime number.")


# Assignment-05

numbers = [12,45,7,89,23,45,2]

print("Length of array : ", len(numbers))
print("Maximum in array : ", max(numbers))
print("Minimum in array : " , min(numbers))
total = sum(numbers)
print("Sum of array : ", total)
print("Sorted list : ", sorted(numbers))
print("Absolute value of -100" , abs(-100))

for ind, num in enumerate(numbers):
    print(ind, " : ", num) 