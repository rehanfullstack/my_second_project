num1 = (int(input("Enter a number:")))
op = input("Enter operator:")
num2= int(input("Enter a number:"))

match (op):
    case '+':
        print("Add =",num1+num2)
    case '-':
        print("sub =",num1+num2)
    case '/':
        print("Div =",num1+num2)
    case '*':
        print("mul =",num1+num2)
    case _:
        print("Invalid operator")
        