def add(n1,n2):
    print("add =",n1+n2)
def sub(n1,n2):
    print("sub =",n1+n2)
def mul(n1,n2):
    print("mul =",n1+n2)
def div(n1,n2):
    print("div =",n1+n2)


n1=int(input("Enter first number:"))
n2=int(input("Enter second number:"))
op=input("Eneter a operator:")
match(op):
    case '+':
        add(n1,n2)
    case'-':
        sub(n1,n2)
    case '*':
        mul(n1,n2)
    case '/':
        div(n1,n2)