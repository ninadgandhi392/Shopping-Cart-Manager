# 18 July 2026
# Project of ATM
print("Welcome To the Atm")
print("You can enter exit any time to exit")
# num = input("Enter any character :")          
while True:
    print("1.Check Balance")
    print("2.Deposit")
    print("3.Withdraw")    
    print("4.Exit")
    num = input("Enter any character :")
    if(num == "1" or num == "Check Balance"):
        print("Your available balance is 1000000/- ")
    elif(num == "2" or num == "Deposit"):
        print(" 100000/- deposited ")
    elif(num == "3" or num == "Withdraw"):
        print("Your withdraw amount is 20000")
    elif(num == "4" or num == "Exit" or num == "exit"):
        break
    else:
        print("Please enter valid character.")
print("Thankyou. \n Please visit again.")        

         