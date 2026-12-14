# Student Marks Management (For one student)
# 13-08-2026
def view (name , student):
    print(name)
    for subject , marks in student.items():
        print("Subject:",subject,"\tMarks:",marks)
    print("Thankyou")    
def add (student,subject,marks):
    if subject in student.keys():
        print("It already exist in student marks record")
    else:    
       student[subject]= marks
    return student
def search (student , subject ):
    print("Searching.......")
    if subject in student.keys():
        print("Yes it is there")
    else:
        print("It is not there")    
def update (student,subject,marks):
    print("Updating....")
    if subject in student.keys():
            if student[subject]==marks:
                print("Old marks and new marks are the same")
            else:
                student[subject]=marks 
    else:
        print("This subject do not exists in student marks management")                   
def delete (student , subject):
    if subject in student.keys():
        del student[subject]
        print("Subject delete successfully from student marks record")
    else:
        print("This Subject is not in the student marks record")
    return student        
def highest (student):
    highest_subject = max(student, key=student.get)
    highest_marks = student[highest_subject]
    print("Highest mark subject is:",highest_subject,"Its marks are :",highest_marks)       
def average (student):
    sum = 0
    for value in student.values():
        sum = sum + value
    av = sum/len(student.values())
    return av    
print("Welcome")
name = input("Enter the name of student :")
name = name.title()
student = {
}
while True:
    print("Menu")
    print("1.Add subject \n 2.View subjects \n 3.Search subject \n 4.Update subject \n 5.Delete subject \n 6.Highest subject \n 7.Average marks \n 8.Exit")
    num = int(input("Enter the suitable number from the menu"))
    if num == 1:
        subject = input("Enter the subject you want to add ")
        subject = subject.title()
        marks = int(input("Enter the marks of above subject"))
        student = add (student,subject,marks)
        print("Marks added succesfully")
    elif num == 2:
        view(name,student)  
        print("Thank You")  
    elif num == 3:
        subject = input("Enter the subject you want to search in student marks record ")
        subject = subject.title()
        search (student, subject)
        print("Thank You")
    elif num == 4:
        subject = input("Enter the subject you want to update in student marks record")
        subject = subject.tittle() 
        marks = int(input("Enter the updated marks for above subject")) 
        student = update(student,subject,marks)  
        print("Thank You")
    elif num == 5:
        subject = input("Enter the subject you want to delete from student marks record")
        subject = subject.title()
        student = delete (student,subject)
        print("Thank You")
    elif num == 6:
        highest(student)
        print("Thank You")
    elif num ==7:
        a = average(student)
        print("Average of student marks record is",a)
    elif num == 8:
        break
    else:
        print("Enter the suitable number from the menu")    


                
