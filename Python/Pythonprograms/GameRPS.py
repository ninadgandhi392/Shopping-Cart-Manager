import random
# 1-Player
# 2-Computer
count1 = 0 # Player counter
count2 = 0 # Computer counter
count3 = 0 # Tie counter

event = ["rock","paper","scissor"]
while True:
    print("Menu \n1.Y-yes \n2.N-no")
    ch = input("Do you want to play :")
    if ch == "Y":
     event1 = input("Rock Paper Scissor") 
     event1.lower()
     print(event1)
     event2 = random.choice(event) # computer randomly give one choice
     print(event2)
     if event1=="rock" and event2 == "paper":
          print("Computer wins!!!!")
          count2 = count2 + 1
     elif event1 =="scissor" and event2=="rock":
         print("Computer wins!!!!")
         count2 = count2 + 1
     elif event1=="paper" and event2=="scissor":
         print("Computer wins!!!!")
         count2 = count2 + 1
     elif event1=="paper" and event2=="rock":
         print("You wins!!!!")
         count1 = count1 + 1
     elif event1=="rock" and event2=="scissor":
         print("You wins!!!!")
         count1 = count1 + 1 
     elif event1=="scissor" and event2=="paper":
         print("You wins!!!!")
         count1 = count1 + 1
     elif event1 == "scissor" and event2 == "scissor":
          print("Tie")
          count3 = count3 + 1
     elif event1 == "rock" and event2 == "rock":
          print("Tie")
          count3 = count3 + 1
     elif event1 == "paper" and event2 == "paper":
          print("Tie") 
          count3 = count3 + 1                                        
    else:
       break
print(count1)
print(count2)  
print(count3)      