# Using list - to store multiple grades
student_grades = [85,92,78,95,88,76,90]
print("Student Grades (List):",student_grades)
print("Student Grades (List):",sum(student_grades)/len(student_grades))
print("Student Grades (List):",max(student_grades))
print("Student Grades (List):",min(student_grades))
print()

#usig set -  to find unique grades
unique_grades = set(student_grades)
print("Unique Grades (Set):",unique_grades)
print("Number of different grades:",len(unique_grades))

# using Tuple - to stpre immutable student info
student_info = ("alice",92,"Grade A")
print("Student Info (Tuple):",student_info)
print("Student Info (Tuple):",student_info[0])
print("Student Info (Tuple):",student_info[1])
print("Student Info (Tuple):",student_info[2])
print()

#combining all three

print("=== Summary ===")
grades_list = [85,92,78,95,88]
grades_set = set(grades_list)
top_students = ("bob", max(grades_list),"Top prefences")

print("All grades:",grades_list)
print("uinque Grades:",grades_set)
print("Top student info:",top_students)




