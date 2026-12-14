## Student Marks Analyzer 
## 01-08-2026
marks = [485,489 , 369 , 421 , 300]
print("Student Marks Analyzer")
while True :
    print("MENU")
    print("1.Add Student Mark \n2.View All Marks \n3.Find Highest Mark \n4.Find Lowest Mark \n5.Calculate Average Marks \n6.Count Students \n7.Search Marks by Student Number \n8.Exit")
    num = int(input("Enter the suitable number from the menu"))
    if num == 1:
        mark = int(input("Enter the marks of student you want to add"))
        marks.append(mark)
        print("Marks are added successfully")
    elif num == 2:
        print("Available Marks")
        i = 0
        while i < len(marks):
            print("Student no :",(i+1),"=",marks[i])
            i = i + 1
    elif num == 3:
        print("The highest marks are secured by the student no:",marks.index(max(marks))+1,"and he has secured total marks =",max(marks))
    elif num == 4:
        print("The lowest marks are secured by the student no:",marks.index(min(marks))+1,"and he has secured total marks =",min(marks))
    elif num == 5:
        average = sum(marks)/len(marks)
        print("Average marks of total number of students are :",average)
    elif num == 6:
        count = len(marks)
        print("Total number student's marks added",count)
    elif num == 7:
        student = int(input("Enter the student no which marks you want :"))
        print("The marks secured by student no :",student,"is",marks[student-1])
    elif num == 8:
        break
    else:
        print("Enter suitable number from the menu")
print("Thank You")                        
        

               