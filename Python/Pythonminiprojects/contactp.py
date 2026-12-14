# 16 August 2026
# Contact book
def add_conact (contacts,name):
    if name in contacts.keys():
        print("It already exists in the contact book")
    else:
        contacts[name] = {}
        print("Contact add successfully in the contact book")
    return contacts 
def view_contact (contacts):
    print("Available contacts in contact book")
    i = 0
    for contact in contacts.keys():
        i += 1
        print(i,".",contact) 
def search_contact (contacts , name):
    print("Searching....")
    if name in contacts.keys():
        print("Yes this",name, "exist in the contact book") 
        print(contacts[name]) 
    else:
        print("Sorry",name,"doesn't exist in contact book")  
def add_phone (contacts , name, phone):
    if name in contacts.keys():
      contacts[name]["Phone"]= phone
      print("Phone successfully added to the contact detail of",name)
    else:
        print("First add",name,"in the contact book and then add the phone") 
    return contacts
def add_city (contacts,name,city):
    if name in contacts.keys():
      contacts[name]["City"]= city
      print("City successfully added to the contact detail of",name)
    else:
       print("First add",name,"in the contact book and then add the city") 
    return contacts                   
def update_phone (contacts , name, phone ):               
    if name in contacts.keys():
        if contacts[name]["Phone"] == phone:
             print("The new number and the old number are the same of",name)
        else:
            contacts[name]["Phone"] = phone
            print("New phone added successfully for the ",name)
    else:
        print(name,"is not in the contact book to update its phone number you have to add him in the contact book")
    return contacts 
def update_city (contacts,name,city):
    if name in contacts.keys():
        if contacts[name]["City"] == city:
                 print("The new city and the old city are the same of",name)
        else:
                contacts[name]["City"] = city
                print("New phone added successfully for the ",name)
    else:
            print(name,"is not in the contact book to update its city you have to add him in the contact book")
    return contacts
def delete (contacts,name):
    if name in contacts.keys():
        del contacts[name]
        print(name,"successfully deleted from the contact book")
    else:
        print("is already not in the contact book")
    return contacts   
def view_contact_details (contacts,name):
    print("Available information")
    print("Name:",name)
    for keys , value in contacts[name].items():
        print(keys,":",value)
def add_email (contacts,name,email):
    if name in contacts.keys():
        if contacts[name]["Email"] == email:
            print("Entered email is same as original one")
        else:
            contacts[name]["Email"] = email
            print("Email successfully added to the contact book ")
    else:
        print(name,"is not in the contact book")
    return contacts 
def count_contacts (contacts):
    count = 0
    for name in contacts.keys():
        print(name)
        count = count+1
    return count
def search_by_number (contacts,phone):
    for name in contacts.keys():
        if contacts[name]["Phone"]==phone:
            print("This number is of",name)
print("Welcome")
contacts = {
    "Rahul": {
        "Phone": 9876454321,
        "City": "Mumbai",
        "Email": "xyz@gmail.com"
    },
}
print("Contact Book")
while True:
    print("MENU")
    print("1.Add Contact \n2.View Contact \n3.Search Contact \n4.Add/Update Contact \n5.Delete Contact \n6.View contact details \n7.Total Contacts \n8Search By Number \n9.Exit")
    num = int(input("Enter the suitable number from the menu for sepcific task "))
    if num == 1:
        name = input("Enter the name which you want to add in contact book :")
        name = name.title()
        contacts = add_conact(contacts,name)
        print("Thank You")
    elif num == 2:
        view_contact(contacts)
        print("Thank You")
    elif num == 3:
        name = input("Enter the name that you want to search in contact book :")
        name = name.title()
        search_contact(contacts,name)
        print("Thank You")  
    elif num == 4:
        print("Menu")
        print("1.Add information for new contact \n2.Update information for existing contact")
        num = int(input("What would you like to do "))
        if num == 1:
           name = input("Enter the name for which you have to add information ")
           name = name.title()
           while True:
            print("1.Phone \n2.City \n3.Email \n4.Exit ") 
            num = int(input("What would you like to update ?"))
            if num == 1:
             phone = int(input("Enter the phone number for above newly added contact"))
             contacts = add_phone(contacts,name,phone)
             print("Thank You")
            elif num ==2:
             city = input("Enter the name of the city you want to add for above contact") 
             city = city.title()
             contacts = add_city(contacts,name,city)
             print("Thank You")
            elif num == 3:
             email = input("Enter the the email of the above name")
             email = email.lower()
             contacts = add_email(contacts,name,email)
             print("Thank You")  
            elif num == 4:
             print("Thank You")
             break
            else:
               print("Enter the suitable number from the above menu")   
        elif num == 2:
            name = input("Enter the name for which you have to update the information ")
            name = name.title()
            while True:
              print("1.Phone \n2.City \n3.Email \n4.Exit ") 
              num = int(input("What would you like to update ?"))
              if num == 1:
               phone = int(input("Enter the updated phone number for above contact"))
               contacts = update_phone(contacts,name,phone)
               print("Thank You")
              elif num ==2:
                city = input("Enter the name of the city you want to update for above contact") 
                city = city.title()
                contacts = update_city(contacts,name,city)
                print("Thank You")
              elif num ==3:
                 email = input("Enter the updated email for above contact")
                 email = email.lower()
                 contacts = add_email(contacts,name,email)
                 print("Thank You")  
              elif num == 4:
                 print("Thank You")
                 break  
              else:
                print("Enter the suitable number from the above menu")
        else:
            print("Enter the suitable number from the above menu")  
    elif num == 5:
         name = input("Enter the name you want to delete from the contact book ")
         name = name.title()
         contacts = delete(contacts,name)
         print("Thank You")
    elif num == 6:
           name = input("Enter the name whose details you want :")
           name = name.title()
           view_contact_details(contacts,name)
           print("Thank You")
    elif num == 7:
         c = count_contacts
         print("Total number of contacts in contacts book",c)
         print("Thank You")
    elif num == 8:
        phone = int(input("Enter the specific phone number to search its respected contact name"))
        search_by_number(contacts,phone)
        print("Thank You")     
    elif num == 9:
        print("Thank You")
        break
    else:
        print("Enter the suitable number from the above menu")  