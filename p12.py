# function n parameters
def greet(*args):
    sum = 0
    for a in args:
        sum = sum+a
        print(sum)

greet(1,2,3,4,5)