cb={"Police":100,"Fire":101,"Ambulance":110}

def add(name :str,number:int):
    f=open("name.txt","a")
    if name in cb:
        print("Name already exixt")
    else:
        cb[name]=-number
        f.write(f"{name} : {number}\n")
        print(f"\n\n{name} added successfully\n\n")


def update(name :str,newnumber:int):
    if name in cb:
        cb[name]=newnumber
        print(f"\n\n {name} update succesfully\n\n")
    else:
        print("name not found")

def delete(name:str):
    if name in cb:
        del cb[name]
        print(f"\n\n {name} deleted succesffully \n\n")
    else:
        print("name not found")

def search(name:str):
    if name in cb:
        print(f"\n\n {name} : {cb[name]}\n\n")
    else:
        print("Name not found")

def display():
    for k,v in cb.items():
        print(k,":",v)

display()
add("Alice",9870456771)
display()

update("Alice",97768964988)
display()

delete("Alice")
display()

search("Alice")
search("police")

while True:
    print("\n \n1.add\n2.update\n3.delete\n4.search\n5.display\n6.exit")
    choice=int(input("Enter your choice"))
    match choice:
        case 1:
            name=input("Enter name: ")
            number=int(input("Enter a number"))
            add(name,number)
            
        case 2:
            name=input("Enter name: ")
            number=int(input("Enter new number"))
            update(name,number)
        case 3:
            name=input("Enter name: ")
            delete(name)
        case 4:
            name=input("Enter nme: ")
            search(name,number)
        case 5:
            display()
        case 6:
            print("Exiting ")
            break
        case 7:
            print("Invalid choice")



# with open('contact.txt','w') as file:
#     file.write(display)
#     print("Content copie to file")
