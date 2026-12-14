name = input("Enter the student name : ")
physics = int(input("Enter the marks of physics"))
mathematics = int(input("Enter the marks of mathematics"))
chemistry = int(input("Enter the marks of chemistry"))
biology = int(input("Enter the marks of biology"))
english = int(input("Enter the marks of english"))
total = physics + mathematics + chemistry + biology + english
percentage = (total/500)*100
if(percentage<0):
    grade = "Invalid percentage error in the marks input ."
elif(0<=percentage and percentage<35):
    grade = "Grade F"
elif(35<=percentage and percentage<50):
    grade = "Grade D"
elif(50<=percentage and percentage<70):
    grade = "Grade C"
elif(70<=percentage and percentage<80):
    grade = "Grade B"
elif(80<=percentage and percentage<90):
    grade = "Grade B+"
elif(90<=percentage and percentage<95):
    grade ="Grade A"
elif(95<=percentage and percentage<=100):
    grade ="Grade A+"
else: 
    grade = "Enter marks are invalid please check "
print("Student Profile")
print("Name :",name)
print("Total Marks :",total)
print ("Percentage :",percentage)
print(grade)