# wap to find the grade of a student accept the maarks p,c,m and marks and calculate its average

p = int(input("Enter a physics marks:"))
c = int(input("Enter a chemistry marks:"))
m = int(input("Enter a maths marks:"))

avg = (p+c+m)/3

if avg >= 90:
    print("O grade")
elif avg >= 85:
    print("A grade")
elif avg >= 75:
    print("b grade")
elif avg >= 65:
    print("c grade")
elif avg >= 55:
    print("d grade")
elif avg >= 45:
    print("e grade")
elif avg >= 35:
    print("f grade")
elif avg < 35:
    print("KT")