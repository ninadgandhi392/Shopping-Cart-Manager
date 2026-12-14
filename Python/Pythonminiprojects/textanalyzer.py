print("Hello")
sentence = input("Enter the text you want to analyse")
while True :
 print("Menu")
 print("1.Count Character \n2.Count words \n3.Count vowels \n4.Reverse Text \n5.Check Palidroma \n6.Convert to uppercase \n7.Exit")
 num = int(input("Enter the specific number to perform a specific task"))
 if num == 1:
    length = len(sentence)
    print("Length of the sentence is :",length)
    print("Thank You")
 elif num == 2:
    words = sentence.split()
    c = len(words)
    print("Number of words in sentence :",c)
    print("Thank You")
 elif num == 3:
    vowels = 0
    for n in sentence:
        if (n=="a"or n=="e" or n =="i" or n=="o" or n=="u"):
            vowels = vowels + 1
    print("Number of vowels in sentences :",vowels)
    print("Thank You")
 elif num ==4:
    sentence1 = sentence[-1::-1]
    print(sentence1)
    print("Thank You")
 elif num == 5:
    sentence2 = sentence[-1::-1]
    if sentence2 == sentence:
        print("Yes it is s palidroma")
    else:
        print("No it is not a palidroma")
        print("Thank You")
 elif num ==6:
    sentence = sentence.upper()
    print(sentence)
    print("Thank You")
 elif num == 7:
    print("Thank You")   
    break
 else:
    print("Enter the valid number")



