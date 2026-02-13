with open('c2.txt' ,'r') as file:
    content  = file.read()

with open('c8.txt','w') as file:
    file.write(content)
    print("Content copied to c8.txt")
