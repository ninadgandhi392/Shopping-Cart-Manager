import math
a = int(input("Enter the value of 'a' :"))
b = int(input("Enter the value of 'b' :"))
c = int(input("Enter the value of 'c' :"))
Dis = (b*b)-4*a*c
sqrt = math.isqrt(Dis)
if (Dis<0):
    print("Roots are imaginary not real")
    root1 , root2 = -b/(2*a) , (-Dis/2*a)**0.5
    print("The roots of equation are :", root1 , root2)
elif(Dis==0):
    print("Roots are real and equal")
    root1 , root2 = (-b+(Dis**0.5))/2*a , (-b+(Dis**0.5))/2*a
    print("The roots of equation are :", root1 , root2)
else:
    print("Roots are real and unequal")
    if(sqrt*sqrt==Dis):
        print("Roots are rational") 
        root1 , root2 = (-b+(Dis**0.5))/2*a , (-b-(Dis**0.5))/2*a
        print("The roots of equation are :", root1 , root2)
    elif(sqrt*sqrt!=Dis):
        print("Roots are irrational") 
        root1 , root2 = (-b+(Dis**0.5))/2*a , (-b-(Dis**0.5))/2*a
        print("The roots of equation are :", root1 , root2)