# 20 July 2026
# Student Management System using Function
def input_marks (m1 , m2 , m3 , m4 , m5):
    Totalmarks = m1 + m2 + m3 + m4 + m5
    return Totalmarks 
def calculate_percentage (Total):
    percentage = (Total/500)*100
    return percentage
def calculate_garde (percent):
    if percent<0:
        Grade = "Wrong mark are input"
    elif (0<percent and percent<35):
        Grade = "Grade F"
    elif (35<=percent and percent<50):
        Grade = "Grade D"
    elif (50<=percent and percent<70):
        Grade = "Grade C"
    elif(70<=percent and percent<80):
        Grade = "Grade B"                
    elif(80<=percent and percent<90):
        Grade = "Grade B+"
    elif(90<=percent and percent<95):
        Grade = "Grade A+"
    elif(95<=percent and percent<=100):
        Grade = "Grade B"
    else:
        Grade = "Input marks are wrong"    
    return Grade 
def display_distin (per):
    if per<75:
         distintion = "Sorry you have not got distinction"           
    else:
        distintion = "Congrajulation you have got the distinction"
    return distintion
def display_result (name ,Total , percentage , grade , distinction):
    print("Student Result")
    print("WELCOME")
    print("Name of student :",name)
    print("Total marks are :",Total)
    print("Percentage are :",percentage)
    print("Grade secured is", grade)    
    print(distinction)
    print("Thank You")
print("Mark input system")
while True:
    word = input("Enter the character :")
    if word =="exit":
        break
    else:    
     name = input("Enter the name of Student :")
    print("Give marks of subject")
    m1 = int(input("Enter the marks of mathematics :"))
    m2 = int(input("Enter the marks of physics :"))
    m3 = int(input("Enter the marks of chemistry :"))
    m4 = int(input("Enter the marks of Biology :"))
    m5 = int(input("Enter the marks of English :"))
    T = input_marks(m1 , m2 , m3 , m4 , m5)
    P = calculate_percentage(T)
    G = calculate_garde(P)
    D = display_distin(P)
    display_result(name ,T ,P ,G ,D)
