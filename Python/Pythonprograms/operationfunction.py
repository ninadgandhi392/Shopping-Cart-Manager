# 19 July 20206
# Project (Function to solve various operation)
def lengthofstring (word):
    return len(word)
def factorial (n):
    fact = 1
    index = 1 
    while index <= n:
        fact *= index 
        index += 1
    return fact 
def sum (n):
    s = 0
    i = 1
    while i<=n:
        s += i
        i += 1
    return s
def product (n , n1):
    return n*n1
def addition (n , n1):
    return n+n1
def division (n , n1):
    return n1/n
def minus (n , n1):
    return n - n1
def power (n , n1):
    return n**n1
num = int(input("Enter the number :"))
num2 = int(input("Enter the second number :"))
operation = input("Enter the operation you want")
if operation == "Fact":
  FactorialN = factorial(num)
  print("Factorial of",num,"is",FactorialN)
elif operation == "s":
    SumN = sum(num)
    print("Sum till",num,"is",SumN)
elif operation == "product":
    multiple = product(num , num2)
    print("Product of",num,"&",num2,"is",multiple)
elif operation == "addition":
    add = addition(num,num2)
    print("Addition of",num,"&",num2,"is",add)
elif operation == "division":
    div = division(num , num2)
    print("Division of", num,"&",num2,"is",div)
elif operation == "minus":
    m = minus(num, num2)
    print("Minus of", num,"&",num2,"is",m)
elif operation == "power":
    p = power(num , num2)
    print("Power of", num,"&",num2,"is",p)


