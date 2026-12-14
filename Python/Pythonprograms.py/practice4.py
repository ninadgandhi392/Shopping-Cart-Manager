n = int(input("Enter the number :"))
digits = int(input("Enter the number of digits in number :"))
if digits ==5:
    d1 = n//10000
    c = n%10000
    d2 = c//1000
    a = c%1000
    d3 = a//100
    b = a%100
    d4 = b//10
    d5 = b%10
    sum4 = d1 + d2 + d3 + d4 + d5 
    s1 = sum4//10
    s2 = sum4%10
    sum = s1+s2
    s11 = sum//10
    s12 = sum%10
    suma = s11+ s12
elif digits==6:
    d1 = n//100000
    c = n%100000
    d2 = c//10000
    a = c%10000
    d3 = a//1000
    b = a%1000
    d4 = b//100
    e = b%100
    d5 = e//10
    d6 = e%10
    sum4 = d1 + d2 + d3 + d4 + d5 + d6 
    s1 = sum4//10
    s2 = sum4%10
    sum = s1+s2
    s11 = sum//10
    s12 = sum%10
    suma = s11+ s12
elif digits ==4:
    d1 = n//1000
    c = n%1000
    d2 = c//100
    a = c%100
    d3 = a//10
    d4 = a%10
    sum4 = d1+d2+d3+d4
    s1 = sum4//10
    s2 = sum4%10
    sum = s1+s2
    s11 = sum//10
    s12 = sum%10
    suma = s11+ s12
elif digits == 3:
    d1 = n//100
    c = n%100
    d2 = c//10
    d3 = c%10
    sum4 = d1+d2+d3
    s1 = sum4//10
    s2 = sum4%10
    sum = s1+s2
    s11 = sum//10
    s12 = sum%10
    suma = s11+ s12
elif digits == 2:
    d1 = n//10
    d2 = n%10
    sum = d1 + d2
    s11 = sum//10
    s12 = sum%10
    suma = s11+ s12
else:
    suma = n    


# print(sum4)
# print(sum)
print(suma)

