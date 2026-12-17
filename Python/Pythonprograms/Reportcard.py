# 16 July 2026
# Project on report card
name = input("Enter the name of student")
phy = int(input("Enter the marks of physics"))
chem = int(input("Enter the marks of chemistry"))
math = int(input("Enter the marks of mathematics"))
bio = int(input("Enter the marks of biology"))
eng = int(input("Enter the marks of english"))
totalmarks = phy+chem+math+bio+eng
percentage = (totalmarks/500)*100
if(percentage<0):
    print("Enter the valid marks because percentage are not coming valid ")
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
    grade = "Grade A"
elif(95<=percentage and percentage<=100):
    grade = "Grade A+"
else:
    grade = "Marks are invalid"
if(percentage<0):
    Dis = "Percentage are invalid" 
elif(0<=percentage and percentage<35):
    Dis = "Sorry you are Fail"
elif(35<=percentage and percentage<75):
    Dis = "You didn't got distinction"
elif(75<=percentage and percentage<=100):
    Dis = "Congrajulation you got the distinction"
else:
    Dis = "Percentage are invalid"
print("Report Card of Student")
print("Name of Student:",name)
print("Total marks are :", totalmarks)
print("Percentage are :", percentage)
print("Grade is :", grade)
print(Dis)            

