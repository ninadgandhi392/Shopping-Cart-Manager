def add_stud (students,student):
  if student in students.keys():
    print("Student already exist in the students record ")
  else:
    students[student] = {}
    print("Student name added successfully in students record")
  return students  
def view_students (students):
  i = 0
  print("Number of students in student record")
  for student in students.keys():
    print(i+1,student)
def search_student (students,student):
  if student in students.keys():
    print(student,"exists in the students record ")
  else:
    print(student,"doesn't exists in the students record ")  
def delete_student (students,student):
  if student in students.keys():
    del students[student]
    print(student,"is successfully deleted from the student record")
  else:
    print(student,"already doesn't exist in the student record")
  return students    
def add_marks (students,student,subject,mark):
  if student in students.keys():
    if subject in students[student].keys():
      students[student][subject] = mark
      print("Marks successfully added to the students record ")
  else:
    print(student,"already doesn't exist in the student record")      
  return students
def calculate_average (students,student):
  n = len(students[student].keys)
  sum = 0
  for m in students[student].values():
    sum = sum + m 
  a = sum/n
  return a
def highest_scorer(students):
  sum = 0
  for student in students.keys():
    for subject in students[student].values():
      


students = {
    "Ninad":{
        "Physics":89,
        "Biology":78,
        "Math":69,
        "Chemistry":70,
    },
}
print("WELCOME")
while True:
 print("MENU")
 print("1.Add Student \n2.View Student \n3.Search Student \n4.Delete Student \n5.Add Marks \n6.Calculate Average \n7.Find the highest scorer \n8.Show passes students \n9.Exit")
 num = int(input("Enter suitable number from the menu"))
 if num == 1:
   try:
     student = input("Enter student name")
     if student.isdigit():
       raise ValueError("You cannot type numbers as name")
   except ValueError as e:
     print("ERROR",e)
   student = student.title()
   students = add_stud(students,student)
   print("Thank You")
 elif num == 2:
   view_students(students)
   print("Thank You")
 elif num ==3:
   try:
    student = input("Enter the name of student you want to search in students record  ")  
    if student.isdigit():
      raise ValueError("You cannot type numbers as name")
   except ValueError as e:
     print("ERROR",e)
   student=student.title() 
   search_student(students,student)
   print("Thank You")
 elif num ==4:
   try:
    student = input("Enter the name of student you want to search in students record  ")  
    if student.isdigit():
      raise ValueError("You cannot type numbers as name")
   except ValueError as e:
      print("ERROR",e)
   student=student.title() 
   students = delete_student(students,student)
   print("Thank You")
 elif num == 5:
   try:
    student = input("Enter the name of student you want to add marks in students record  ")  
    if student.isdigit():
      raise ValueError("You cannot type numbers as name")
   except ValueError as e:
      print("ERROR",e)
   student=student.title()
   try:
     subject = input("Enter the subject for which marks you want to add in students record")
     if subject.isdigit():
       raise ValueError("You cannot type numbers as subject")
   except ValueError as e:
     print("ERROR",e)
   subject = subject.title()
   try:
     mark = int(input("Enter the marks of the students"))
   except ValueError as e:
     print("ERROR",e)
   try:
     if mark<0:
       raise ValueError("Marks cannot be in negative")
     elif mark>100:
       raise ValueError("Marks cannot be above 100")
   except ValueError as e:
     print("ERROR",e)
   students = add_marks(students,student,subject,mark)
   print("Thank You")
 elif num ==6:
   try:
    student = input("Enter the name of student you want to add marks in students record  ")  
    if student.isdigit():
      raise ValueError("You cannot type numbers as name")
   except ValueError as e:
      print("ERROR",e)
   student=student.title()
   av = calculate_average(students,student)
   print("Average of student :",av)
   print("Thank You")
          
     
   
     


