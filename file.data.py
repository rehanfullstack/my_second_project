name=(input("Enter a name:"))
Age=(input("Enter a age:"))

# print(name,age)

file = open("data.txt", "a")
file.write("Name: " + name + ", Age: " + Age + "\n")
file.close()
print("Data save succesfully:")