# Students Marks Management (For multiple student)
# 14-08-2026
def add (students,student):
    if student in students.keys():
        print("It already exist in students management record")
    else:
        students[student] = {}
        print("Studnet added successfully in students management record")
    return students 
def view_all_students (students):
    print("Available Students")
    i = 1
    while i <= len(students.keys()):
        print(i, student)
        i+=1 
def search (students,student):
    if student in students.keys():
        print("This student exist in students management record",student)
    else:
        print("This student does not exist in students management record",student) 
def add_subject (students,student,subject,marks):
    if student in students.keys():
        students[student][subject] = marks
        print("Student marks added successfully in student management record")
    else:
        print(student,"is not in the students management record please add the student first before adding its marks")
def update_subject (students,student,subject,marks):
    if student in students.keys():
        print("Yes student is there in the student management system you can update the marks")
        if subject in students[student]:
            students[student][subject]= marks 
            print("Marks updated successfully")
        else:
            print("This subject is not there in student list")
    else:
        print(student,"is not there in students management record so you can update its marks")
    return students    
def delete (students,student):
    if student in students.keys():
        del students[student]
        print(student,"successfully deleted from the student management record")
    else:
        print(student,"is already not exist in student management record")
    return students  
def calculate_average(students,student):
    sum = 0 
    for value in students[student].values():
        sum +=value
    a = sum/(len(students[student].values()))    
    return a
def highest (students , student):
    if student in students.keys():
      highest_subject = max(students[student],key=students[student].get)
      highest_marks = students[student][highest_subject]
      print("Subject:",highest_subject,"Marks:",highest_marks)
    else:
        print(student,"is not there in student management record")                                                      
print("WELCOME")
students = {
    "Ninad":{
        "Physics":89,
        "Maths":90,
    },
    "Ranjan":{
        "Physics":84,
        "Maths":96,
        
    }
}
while True:
    print("MENU")
    print("1.Add Student \n2.View All Student \n3.Search Student \n4.Add/Update Subject Marks \n5.Delete Student \n6.Calculate Student Average \n7.Find Student's Highest Subject \n8.Exit ")
    num = int(input("Enter the suitable number from the menu"))
    if num == 1:
        student = input("Enter the name of student you want to add in student management record")
        student = student.title()
        students = add (students,student)
        print("Thank You")
    elif num == 2:
        view_all_students(students)
        print("Thank You")
    elif num == 3:
        student = input("Enter the student name you want to search for in students management record")
        student = student.title()
        search(students,student)
        print("Thank You")
    elif num == 4:
        print("Menu")
        print("1.Add Subject \n2.Update subject")
        num1 = int(input("Enter the suitable number from the menu"))
        if num1 == 1:
            student = input("Enter the student name in which you have to add subject marks")
            student = student.title()
            subject = input("Enter the subject you want add in students management record")
            subject = subject.title()
            marks = int(input("Enter the marks for above subject"))
            students = add_subject(students,student,subject,marks)
            print("Thank You")
        elif num1 == 2:
            student = input("Enter the student name in which you have to update subject marks")
            student = student.title()            
            subject = input("Enter the subject you want update in students management record")
            subject = subject.title()
            marks = int(input("Enter the marks for above subject"))
            students = update_subject(students,student,subject,marks)
            print("Thank You")
    elif num == 5:
        student = input("Enter the student name you want to delete from students management record")
        student = student.title()
        students = delete(students,student)
        print("Thank You")
    elif num == 6:
        student = input("Enter the student name which you want its average marks")
        student = student.title()
        average = calculate_average(students,student)
        print("The average marks of",student,"is",average)
        print("Thank You")
    elif num == 7:
        student = input("Enter the student name of which you want highest marks")
        student = student.title()
        highest (students,student)
        print("Thank You")
    elif num == 8:
        break
    else:
        print("Enter the suitable number from the menu ")    






