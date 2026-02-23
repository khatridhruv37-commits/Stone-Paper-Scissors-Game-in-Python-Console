

'''stone=-1
paper=0
scissor=1'''

import random

computer=random.choice([-1,0,1])
user=input("Enter Your Choice: ")
udict={"stone":-1,"paper":0,"scissor":1}
reversedict={-1:"Stone",0:"Paper",1:"Scissor"}

you=udict[user]

print (f"You chose:{reversedict[you]}\nComputer chose:{reversedict[computer]}")

if (computer==you):
    print("It's a Draw!")
else:
    if(computer==-1 and you==0):
        print("You Win!")
    elif(computer==0 and you ==-1):
        print("You Lose!")
    if(computer==0 and you==1):
        print("You Win!")
    elif(computer==1 and you==0):
        print("You Lose!")
    if(computer==1 and you==-1):
        print("You Win!")
    elif(computer==-1 and you==1):
        print("You Lose!")

    

    
    


