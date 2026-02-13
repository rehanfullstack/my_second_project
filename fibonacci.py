t1=0
# t2=1
# print(t1, t2,end="")
# i=3
# while (i<=10):
#     nt= t1+t2
#     print(nt, end="")
#     t1=t2
#     t2=nt
#     i=i+1

n = int(input("Enter a number: "))

a = 0
b = 1

print("Fibonacci Series:")

for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c
