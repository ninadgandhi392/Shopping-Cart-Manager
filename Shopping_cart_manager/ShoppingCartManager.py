## 15-12-2026
#Shopping Cart Manager
name = input("Add your name to the list :")
Listf = []
ListR = []
while True:
    print("Menu \n1.Add Item (If you want to add only one item) \n2.Remove Item \n3.Add Items (If you want to add many items) \n4.Removed Items \n5.Last Item \n6.Total Items \n7.View List \n8.Asecending order list \n9.Removed item list \n.10 Exit")
    ch = int(input("Enter from the respective number from the menu too perform the respective task :"))
    if ch==1:
        items = input("Enter the item to add in the list :")
        items = items.title()
        Listf.append(items)
        print("Thank You")
    elif ch==2:
        items = input("Enter the item you want to remove from the list :")
        items = items.title()
        if items in Listf:
           Listf.remove(items)
           ListR.append(items)
        else:
           print("Item not in the list")   
        print("Thank You")
    elif ch==3:
        m = []
        #  print("Menu \n1.Add \n2.Exit")
        #  ch = int(input("Enter the number from the menu"))
        while True:
          print("Menu \n1.Add \n2.Exit")
          ch = int(input("Enter the number from the menu :"))
          if ch==1:
            items = input("Enter the item you want to add")
            items.title()
            m.append(items)
          else:
            break
        Listf.extend(m)
        print("Thank You")    
    elif ch==4:
       i = 1
       for a in ListR:
          print(i,".",a)
          i = i + 1
    #    ans = input("If you want add any item from the removed list yes or no")
    #    ans.lower()     
       while True:
        ans = input("If you want add any item from the removed list yes or no")
        ans.lower() 
        if ans =="yes":
           item = input("Enter the item you want to add from the removed list")
           item.title()
           Listf.append(item)  
        else:      
          break
        print("Thank You")
    elif ch ==5:
       last_item = Listf[-1]
       print(f"Your last item from the list is {last_item}")
       print("Thank You")
    elif ch ==6:
       total = len(Listf)
       print(f"The total items in the list are {total}")
       print("Thank You")
    elif ch ==7:
        j = 1
        for p in Listf:
            print(j,".",p)
            j = j + 1
        print("Thank You")
    elif ch == 8:
       a = 1
       Lists = Listf.copy()
       Lists = Lists.sort()
       for q in Lists:
          print(a,".",q)
          a = a + 1
       print("Thank You")
    elif ch==9:
       b = 1
       for o in ListR:
          print(b,".",o)
          b = b + 1
       print("Thank You") 
    elif ch==10:
       print("Thank You")
       break
    else:
       print("Please enter the valid number from the menu")


