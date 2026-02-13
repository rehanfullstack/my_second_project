# print(c.add(10,4))
# print(c.subtract(10,4))
# print(c.multiply(10,4))
# print(c.divide(10,4))
# User definned module
import calculator as c
n1 = int(input("Enter a first number:"))
n2 = int(input("Enter a second number:"))
print("Select operation:\n 1.addition\n 2.subtraction\n 3.multiplication\n 4.division \n5.cuberoot \n6.square")
choice = input("Enter choice(1/2/3/4/5/6):")
match choice:
    case '1':
        print(c.add(n1,n2))
    case '2':
        print(c.subtract(n1,n2))
    case '3':
        print(c.multiply(n1,n2))
    case '4':
        print(c.divide(n1,n2))
    case '5':
        print(c.cub(n1,n2))
    case '6':
        print(c.squ(n1,n2))