# 21 July 2026
# Library management system         
def add_book (Books , book):
    if book in Books:
       print("Book already existed")
    else: 
      Books.append(book)
    return Books
def view_book (Books):
   print("Available Books")
   index = 0 
   while index< len(Books):
      print((index+1),":",Books[index])
      index += 1     
def Search_Books (Books , Kitaab):
   if Kitaab in Books:
      print("Yes it is found and it is at the index :",(Books.index(Kitaab)+1))
   else:
      print("No it is not")  
def Delete_Books (Books , Kitaab1):
   if Kitaab1 in Books:
    Books.remove(Kitaab1)
   else:
      print("Entered book is not in the list")
   return Books  
def Count_Book (Books):
   return len(Books)      
print("Library")
Books = [ "Physics" , "Maths" , "Chemistry" , "Python" ] 
while True:
 ch = input("Enter the character ")
 if ch == "undone":
    print("Menu")
    print("1.Add Book \n 2.Book View \n 3.Search Book \n 4.Delete Book \n 5.Count Book")
    c = input("Enter the suitable option from above menu :")
    if c == "1":
       book = input("Enter the book you want to add")
       Books= add_book(Books , book)
    elif c == "2":
       view_book(Books)   
    elif c == "3":
       Kitaab = input("Enter the books you want to serach for")
       Search_Books(Books , Kitaab) 
    elif c =="4":
       Kitaab1 = input("Enter the books you want to remove")
       Books = Delete_Books (Books , Kitaab1)        
    elif c == "5":
       Length = Count_Book (Books)
       print("Total no of Books in library :",Length)
    else:
       print("Enter proper suitable number from menu")                    
 else:
    break 
