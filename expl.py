# The event that occurs during the run time of  program is exception

num1 = int(input("Enter a first number"))
num2 = int(input("Enter a second number"))

try:
    div = num1/num2
    print(div)
except ZeroDivisionError:
    print("divide by zero is not defined")