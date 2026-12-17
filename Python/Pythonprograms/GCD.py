num1 = int(input("Enter the number 1 for GCD :"))
num2 = int(input("Enter the number 2 for GCD :"))
d1 = []
d2 = []
cn = []
i = 1
j = 1
while i<= num1:
    if num1%i==0:
        d1.append(i)
    i = i + 1
while j<=num2:
    if num2%j==0:
        d2.append(j)
    j = j + 1
for n in d1:
    for m in d2:
        if n==m:
            cn.append(n)
largest = cn[0]
for n in cn:
    if n>largest:
        largest = n
print(cn)                
print(d1)
print(d2)
print(f"{largest} is the GCD of {num1} and {num2}.")
                




