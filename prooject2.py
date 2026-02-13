# simple student grade managements system

# Create a dictionary to store stude names and their grades

students = {
    "Alice":85,
    "Rehan":92,
    "Zoro":78,
    "Yuta":88
}

print(" === Student Grade System ===\n")

#Display all students and grades
print("All students and grades")
print (students)
print()

#Acces specific sstudents grade
print(f"Alice's grade: {students['Alice']}")
print()

# Add new students
students["Saif"] = 95
print("Added Eve with grade 95")
print(students)
print()

# update students grade
students["Zoro"] = 94
print("UPdated Zoros's grade to 94")
print()

#Remove a student

del students["Yuta"]
print("Removed charliue from the system")
print()


#Get all students exixts
if "Rehan" in students:
    print("Alice students nams:")
print()

# Get all students names

print("All students names:",list(students.keys()))
print()

#get all grades 
print("All grades:",list(students.values()))
print()

# caluculate average grade
total = sum(students.values())
average = total /len(students)
print(f"Average grade:{average:.2f}")
