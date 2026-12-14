def view (student):
    for key , value in student.items():
        print("Subject :",key,"Marks :",value)
def add (student , subject , mark):
    if subject in student:
        print("Subject already existed")
    else:    
       student[subject] =mark
    return student
def search (student , subject):
    if subject in student:
        print("Yes,subject exist in student marks record and it secured marks in that subject are :",student[subject])
    else:
        print("No,subject does not exist in student marks record") 
def update (student,subject,marks):
    if subject in student:
        student[subject]=marks
        print("Marks successfully updated")
    else:
        print("Subject is not in student marks record") 
    return student
def delete (student , subject):
    if subject in student:
      del student[subject]
      print("Subject successfully deleted from student marks record ")
    else:
        print("Subject is not in student marks record")
    return student    
def calculate_average (student):
    summation = 0 
    for values in student.values ():
        summation += values
    length = len(student.values)    
    average = summation/length    
    return average
def highest (student):
    h = max(student.items(),key=lambda item:item[1])
    return h             
print("STUDENT MARKS RECORD")
student = {}
name = input("Enter the name of student")
name = name.title
print(name)
while True:
    print("menu")
    print("1.View all subject and marks \n2.Add subject and marks \n3.Search subject \n4.Update marks \n5.Delete subject \n6.Calculate average \n7.Find the highest  \n8.Exit")
    num = int(input("Enter the suitable number from the menu"))
    if num == 1:
        view(student)
        print("This is the total students perform in this sem ")
    elif num == 2:
        subject = input("Enter the subject you want to add in student marks record:")
        subject = subject.title()
        mark = int(input("Enter the mark of above entered subject: "))
        student = add(student,subject,mark)   
    elif num == 3:
        subject = input("Enter the subject you want to check in student marks record ")
        subject = subject.title()
        search(student,subject)
    elif num == 4:
        subject = input("Enter the subject marks you want to update in student marks record")
        subject = subject.title()
        marks = int(input("Enter the updated marks of above subject "))
        student = update(student,subject,marks)
    elif num == 5:
        subject = input("Enter the subject you want to delete from student mark record :")
        subject = subject.title()
        student = delete(student,subject)
    elif num == 6:
        avg = calculate_average(student)
        print("Student average is :",avg)
    elif num == 7:
        h1 = highest(student)
        print(h1)
    elif num ==8:
        break
    else:
        print("Enter the suitable number from the menu")    
    




