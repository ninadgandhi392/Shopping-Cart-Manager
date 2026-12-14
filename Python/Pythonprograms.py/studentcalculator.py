name = input("Enter your name : ")
Physics = int (input(" Enter the marks of Physics : "))
Chemistry = int (input(" Enter the marks of Chemistry : "))
Mathematics = int (input(" Enter the marks of Mathematics : "))
Biology = int (input(" Enter the marks of Biology : "))
Totalmarks = Physics + Chemistry + Biology + Mathematics
Percentage = (Totalmarks/400)*100
print(name )
print ("Total marks are :",Totalmarks)
print("Percentage are ",Percentage)