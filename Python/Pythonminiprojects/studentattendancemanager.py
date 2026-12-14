def add_student (student , students):
    if student in students:
        print("Student name already existed in student list")
    else:
        students.append(student)
        print("Student name added successfully")
    return students        
def view_student (students):
    print("Available Student in the List")
    i = 0    
    while i < len(students):
        print((i+1),".",students[i])
        i = i + 1
def search_student (student , students):
    if student in students:
        print("Yes it is found and it is on index",students.index(student)+1)
    else:
        print("No it is not in the student list")    
def delete_student (student , students):
    if student in students:
        students.remove(student)
        print("Student name deleted successfully from the student list")
    else:
        print("Student name is not in the list")
    return students        
def sort_student (studnets):
    students.sort()
    return students           
def count_studnet (students):
    c = len(students)
    return c        
students = ["Arya","Anushka","Prasana","Shlok","Mrudula","Kritika","Ranjan","Reva"]
print("Student Attendance Manager")
while True:
    print("MENU")
    print("1.Add student \n2.View student \n3.Search student \n4.Delete student \n5.Sort student \n6.Count student \n7.Exit")
    num = int(input("Enter the suitable number from the menu :"))
    if num == 1:
        student = input("Enter the student name you want to add in student list")
        student = student.title()
        students = add_student (student,students)
    elif num == 2:
        view_student (students)
    elif num == 3:
        student = input("Enter the student name you want to search in student list")
        student = student.title()
        search_student (student , students)
    elif num == 4:
        student = input("Enter the student name you want to delete from the student list")
        student = student.title()
        students = delete_student (student , students)
    elif num == 5:
        students = sort_student (students)
        print("Student list sorted successfully")
    elif num == 6:
        count = count_studnet (students)
        print("Number of student in student list are :",count)
    elif num == 7:
        break
    else:
        print("Enter the suitable number from the menu")
print("Thank You")                                
