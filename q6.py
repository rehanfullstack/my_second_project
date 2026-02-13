num1=int(input("enter a numbber:"))
opp = input("enter a operator")
num2=int(input("enter a second number"))

match(opp):
    case'+':
        print("Add =",num1+num2)
    case'-':
        print("sub =",num1+num2)
    case'*':
        print("Mult =",num1+num2)
    case'/':
        print("div =",num1+num2)
    case _:
        print("invalid operator")
        
