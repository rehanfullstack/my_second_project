# pass the 5 argument and find the minimum

# def greet(*args):
#     max = args[0]
#     for a in args:
#         if (a>max):
#             max = a
#     print(max)
# greet(5,1,3,55,656,78,9,0)

def greet(*args):
    min = args[0]
    for a in args:
        if (a<min):
            min = a
    print(min)
greet(5,1,3,55,656,78,9,0)