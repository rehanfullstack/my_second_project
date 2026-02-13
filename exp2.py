num= [1,2,3,4,6,7,8,9]
try:
    print(num[0])
    print(num[2])
    print(num[8])
except IndexError as e:
    print(e)