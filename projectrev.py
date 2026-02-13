# Using list - to store multiple grades
student_grades = [85,92,78,95,88,76,90]
print("Student Grades (List):",student_grades)
print("Student Grades (List):",sum(student_grades)/len(student_grades))
print("Student Grades (List):",max(student_grades))
print("Student Grades (List):",min(student_grades))
print()

#Using set - to find unique grades
Unique_grades = set(student_grades)
print("Unique Grades (set):",Unique_grades)
print("Number od different:",len(Unique_grades))

#using tuple - to store immutable student info 
student_info = ("alice",92,"Grade A")
print("Student Info (Tuple):",student_info)
print("Student Info (Tuple):",student_info[0])
print("Student Info (Tuple):",student_info[1])
print("Student Info (Tuple):",student_info[2])
print()
