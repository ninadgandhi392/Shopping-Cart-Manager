# Project on attendance of students
print("ATTENDANCE OF CLASS")
present = 0 
absent = 0
Total = 0 
list = []
while True:
    c = (input("Enter u and d"))
    if(c == "u"):
      Student = input("Enter the name of the student")
      list.append(Student)
      ch = (input("Enter p or f"))
      if (ch=="p"):
        present = present + 1
      elif (ch == "f"):
        absent = absent + 1
    else:
       print("Done taking attendence")
       break
attendence_percentage = (present/len(list))*100
print("Total present :", present)
print("Total absent :",absent)
print("Total students" , len(list))
print("Attendance Percentage :",attendence_percentage,"%")    


