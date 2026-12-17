def total (*marks):
   total = 0
   for mark in marks:
      total = total + mark
   return total 
def average (*marks):
   total = 0
   for m in marks:
         total = total + m
   c = len(marks)
   try:
      a = total/c
   except ZeroDivisionError as e:
      print("Caught :",e)
   else:
      return a
def highest (*marks):
    try:
       largest = marks[0]
    except IndexError as e:
       print("Caught :", e)
       c = "Error Happened"   
       return c
    for mark in marks:
       if largest < mark:
          largest = mark
    return largest 
def samllest (*marks):
   try:
      small = marks[0]
   except IndexError as e:
      print("Caught :", e)
      c = "Error Happened"
      return c      
   for mark in marks:
      if small>mark:
         small = mark
   return small               
name = input("Enter the name of student :")
name = name.title()
marks = []
while True:
    print("Menu \n1.Add mark \n2.Total \n3.Average \n4.Highest \n5.Lowest \n6.Exits") 
    try:
        num = int(input("Enter the number from the menu for suitable task"))
    except ValueError as e:
        print("Caught :",e)
    else:    
      if num == 1:
        try:
         mark = int(input("Enter the marks of above student"))
        except ValueError as m:
           print("Caught :",m)
        else:
           marks.append(mark)
           print("Thank You")
      elif num == 2:
       add = total(marks)
       print("Total of marks is :",add)
       print("Thank You")
      elif num == 3:
       av = average(marks)
       print("Average of marks is ", av)
       print("Thank You")
      elif num == 4:
       h = highest(marks)
       print("Highest marks :",h)
       print("Thank You")
      elif num == 5:
       s = samllest(marks)
       print("Lowest marks are" ,s)
       print("Thank You") 
      elif num == 6:
       print("Thank you")
       break
      else:
       print("Enter the valid number from the menu ")     
             
                                                            