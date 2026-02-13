def count(list):
    element=input("Enter a element")
    count = 0
    for i in list:
        if i == element:
            count+=1
    print(element,"is",count,"times in list")

count(["Apple","Banana","Apple","Apple","Banana","Apple","Apple","Banana","Apple"])