def add(*marks):
  total = 0
  for mark in marks:
    total = total+mark
  return total 
def average(*marks):
  total = 0
  for mark in marks:
      total = total+mark
  c = len(marks)
  try :
   mean = total/c
  except ZeroDivisionError as e:
    print("Caught:",e)
  else:   
   return mean
def highest (*marks):
  try:
   largest = marks[0]
  except IndexError as e:
    print("Caught :",e)
  for mark in marks:
    if largest<mark:
      largest=mark
  return largest
def smallest (*marks):
  try:
   small = marks[0]
  except IndexError as e:
    print("Caught :",e)
  for mark in marks:
      if small>mark:
        small=mark
  return small   
print("Welcome")
name = input("Enter the name of the student :")
print(name)
marks = []
while True:
 print("1.Enter Marks 2.Exit")
 num = int(input("Enter suitable number from the menu"))
 if num ==1:
  try:
   mark = int(input("enter the marks of subject"))
  except ValueError as e:
    print("Caught :",e)  
  try:
       if mark<0:
         raise ValueError("Please Enter valid Marks")
       elif marks<100:
         raise ValueError("Please Enter valid Marks")
  except ValueError as e:
    print("Caught :",e)
  else:
    marks.append(mark)
 elif num == 2:
   break
 else:
   print("Enter the valid number")     
print("Thank You done adding marks")
while True:
  print("1.Total \n2.Average \n3.Highest \n4.Lowest \n5.Exits")
  num1 = int(input("enter the number to perform specific task"))
  if num1 == 1:
    a = add(*marks)
    print("The total of marks is ",a)
    print("Thank You")
  elif num1 == 2:
    av = average(*marks)
    print("The averge of marks is" ,av)
    print("Thank You")
  elif num1 == 3:
    h = highest(*marks)
    print("The highest mark in all subject is", h)
    print("Thank You")
  elif num1 == 4:
      s = smallest (*marks)
      print("The smallest mark in all subject is", s)
      print("Thank You")
  elif num1 == 5:
    break
  else:
    print("Enter suitable number from the menu")    
    
