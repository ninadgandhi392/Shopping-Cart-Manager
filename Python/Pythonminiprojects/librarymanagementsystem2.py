# 17 August 2026
# Library Management System 2
def add_book (library,book):
    if book in library:
        print("The",book," book is already in the library")
    else:
        library[book] ={}
        print("The",book,"book has successfully added in the library")
    return library    
def view_all_book (library):
    print("Available Books")
    for book in library.keys():
        print(book)
def search_book (library,book):
    print("Searching......")
    if book in library.keys():
        print(book,"book is there in the library")
    else:
        print(book,"book is not there in the library")
def add_authur (library,book,authur):
    if book in library.keys():
        library[book]["Authur"]= authur
        print("The authur",authur," name successfully added to the new book called",book)
    else:
        print("Book is not in the library first add the book then add its information")
    return library        
def update_authur (library,book,authur):
    if book in library.keys():
        if library[book]["Authur"] == authur:
            print("The old name and new name of authur of ",book,"is same ")
        else:
            library[book]["Authur"] = authur
            print(authur,"authur successfully added to the book",book)
    else:
        print(book,"book is not there in the library to add or update the information of the book you have to add that book in library")        
    return library
def add_year (library,book,year):
    if book in library.keys():
        library[book]["Year"]= year
        print("The year",year, "successfully added to the new book called",book)
    else:
        print("Book is not in the library first add the book then add its information")
    return library        
def update_year (library,book,year):
    if book in library.keys():
        if library[book]["Year"] == year:
            print("The old year and new year of publication of ",book,"is same ")
        else:
            library[book]["Year"] = year
            print(year,"year successfully added to the book",book)
    else:
        print(book,"book is not there in the library to add or update the information of the book you have to add that book in library")        
    return library
def issue_book (library,issue,book):
    if book in library.keys():
        issue.append(book)
        print("Book issued successfully from the library")
        library[book]["Available"] = False
    else:
        print("Book is not there in the library to issue")
    return issue, library    
def delete (library,book):
    if book in library.keys():
        del library[book]
        print("Book deleted successfully from the library")
    else:
        print("Book doesn't exists in library")
    return library  
def return_book (library , book):
    if book in library.keys():
        if library[book]["Available"] == True:
            print("This book already exist in the library and the book you are returning it is not of library")
        else:
            library[book]["Available"] = True
            issue.remove(book)
            print("Book returned to the library successfully")
    else:
        print("This book does not belong to the library")            
    return library                                            
library = {
    "Python Basics": {
        "Authur":"John",
        "Year":2024,
        "Available":True,
    },
}
print("Library Management sysytem")
print("Welcome")
while True:
    print("Menu")
    print("1.Add Book \n2.View All Book \n3.Search Book \n4.Add/Update Book Information \n5.Issue Book \n6.Return Book \n7.Delete Book \n8.Library Statistics \n9.Exit")
    num = int(input("Enter the suitable number from the menu for the specific task"))
    if num == 1:
        book = input("Enter the book you want to add in Library")
        book = book.title()
        library = add_book(library,book)
        print("Thank You")
    elif num == 2:
        view_all_book
        print("Thank You")
    elif num == 3:
        book = input("Enter the name of the book you want to search in library ")
        book = book.title()
        search_book(library,book)
        print("Thank You")
    elif num == 4:
        book = input("Enter the book name for which you have to add or update information in the library ")
        book = book.title()
        while True:
            print("Menu")
            print("1.Add Information \n2.Update Information \n3.Exit")
            num2 = int(input("Enter the specific number from the menu to perform specific task"))
            if num == 1:
                while True:
                  print("Menu")
                  print("1.Authur \n2.Year \n3.Exit")
                  num1 = int(input("Enter the number from the menu for adding or updating the specific information"))
                  if num1 == 1:
                    authur = input("Enter the authur name for the above book")
                    authur = authur.title()
                    library = add_authur(library,book,authur)
                    print("Thank You")
                  elif num1 == 2:
                    year = int(input("Enter the year of publication of the book to  add in the library"))
                    library = add_year(library,book,year)
                    print("Thank You")
                  elif num1 == 3:
                     print("Thank You")
                     break
                  else:
                     print("Enter the suitable number from the menu for specific task") 
            elif num == 2:
               while True:
                 print("Menu")
                 print("1.Authur \n2.Year \n3.Available \n4.Exit")
                 num1 = int(input("Enter the number from the menu for adding or updating the specific information"))
                 if num1 == 1:
                  authur = input("Enter the authur name for the above book")
                  authur = authur.title()
                  library = update_authur(library,book,authur)
                  print("Thank You")
                 elif num1 == 2:
                  year = int(input("Enter the year of publication of the book to  update in the library"))
                  library = update_year(library,book,year)
                  print("Thank You")
                 elif num1 == 3:
                   if book in library.keys():
                      Available = True
                      print("The book is available in the library")
                   else:
                     Available = False
                     print("The book is not available in the library ")
                     print("Thank You")
                 elif num1 == 4:
                  print("Thank You")
                  break
                 else:
                  print("Enter the suitable number from the menu for specific task")
            elif num2 == 3:
               print("Thank You")
               break
            else:
               print("Enter the suitable number from the menu ")       
    elif num == 5:
        book = input("Enter the book name you want to issue from the library ") 
        book = book.title()
        issue = []
        issue,library = issue_book(library,issue,book)  
        print("Thank You")
    elif num == 6:
        book = input("Enter the book you want to return to the library") 
        book = book.title()
        library = return_book(library,book)
        print("Thank You")          
    elif num == 7:
        book = input("Enter the book name that you want to delete from the library")
        book = book.title()
        library = delete(library,book)
        print("Thank You")
    elif num == 8:
        print("Library Statistics")
        count1 = 0
        for key in library.keys():
            count1 = count1 + 1
        print("Total Number of Book in Library :",count1)
        count2 = 0
        for book in issue:
            count2 = count2 + 1
        print("Total book issued from the library :",count2)
        count3 = count1 - count2
        print("Available books in Library :",count3) 
    elif num == 9:
        print("Thank You")
        break
    else:
        print("Enter valid number from the menu to perform specific task")               





