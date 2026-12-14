income = int(input("Enter your income : "))
if income>1275000:
    if income<1600000:
        tax = 0
        income = income - 400000
        tax = 0 
        income = income - 400000
        tax = tax + 400000*5/100
        income = income - 400000 
        tax = tax + 400000*10/100
        tax = tax + income*15/100
    elif income <2000000:
        tax = 0
        income = income - 400000
        tax = 0 
        income = income - 400000
        tax = tax + 400000*5/100
        income = income - 400000 
        tax = tax + 400000*10/100
        income = income - 400000
        tax = tax + 400000*15/100 
        tax = tax + income*20/100
    elif income <2400000:
        tax = 0
        income = income - 400000
        tax = 0 
        income = income - 400000
        tax = tax + 400000*5/100
        income = income - 400000 
        tax = tax + 400000*10/100
        income = income - 400000
        tax = tax + 400000*15/100
        income = income - 400000
        tax = tax + 400000*20/100 
        tax = tax + income*25/100
    elif income > 2400000:
        tax = 0
        income = income - 400000
        tax = 0 
        income = income - 400000
        tax = tax + 400000*5/100
        income = income - 400000 
        tax = tax + 400000*10/100
        income = income - 400000
        tax = tax + 400000*15/100
        income = income - 400000
        tax = tax + 400000*20/100
        income = income - 400000 
        tax = tax + income*25/100
    print(tax)
else:
    print("Zero tax ")

       