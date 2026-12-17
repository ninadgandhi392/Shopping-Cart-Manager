number = int(input("Enter the number : "))
if(number<0):
    print("Number is negative .")
elif(number==0):
    print("Number is zero .")
elif(0<number):
    print("Number is positive .")
    if(number%2==0):
        print("Number is even .")
    else:
        print("Number is odd")
else:
    print("Enter value is not a number .")            
