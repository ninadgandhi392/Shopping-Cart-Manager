# 27 July 2026
# Moive Collection Manager
def Add_Movie (Movies , movie):
    if movie in Movies:
       print("This movies already exists in list")
    else:   
     Movies.append(movie)
    return Movies
def Veiw_Moives (Movies):
     print("Available Movies")
     index = 0
     while index<len(Movies):
        print((index+1),":",Movies[index])
        index = index + 1
def Search_Movie(Movies , movie):
   if movie in Movies:
      print("Yes it is found and it at index",(Movies.index(movie)+1))
   else:
      print("It is not there") 
def Delete_Movie (Movies , movie):
   if movie in Movies:
      Movies.remove(movie)
   else:
      print("This movie does not exit in the list") 
   return Movies    
def Count_Movie (Movies):
   c = len(Movies)
   return c                  
print("Moive Collection List")
Movies = ["KGF","PUSHPA1","PUSHPA2","DHURENDHAR1","DHURENDHAR2"]
num = int(input("Press 1 to continue \n Press 2 to stop"))
if num==2:
    print("Thank You")
else:
    while True:
     print("Menu")
     print("1.Add Movie. \n 2.Veiw movie. \n 3.Search Movie \n 4.Delete movie \n 5.Count movie \n 6.Exit")
     num1 = input("Enter suitable number from menu ")    
     if num1 =="1":
        movie = input("Enter the movie you want to add in list :")
        movie = movie.upper()
        Movies = Add_Movie(Movies , movie)
     elif num1 =="2":
        Veiw_Moives(Movies)
     elif num1 == "3":
        movie = input("Enter the movie you want to search for")
        movie = movie.upper ()
        Search_Movie (Movies , movie)
     elif num1 == "4":
        movie = input("Enter the movie you want to delete for")
        movie = movie.upper()
        Delete_Movie(Movies , movie)
     elif num1 == "5":
        count = Count_Movie(Movies)
        print("Number of movies are :",count)
     elif num1 == "6":
        print("Thank you")
     else:
        print("Enter the suitable number from the menu") 
              




