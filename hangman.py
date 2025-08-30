wordlist=['apple','orange','banana']
life=3
import random
random=random.choice(wordlist)
randomlist=list(random)
placeholder=["_"]*len(randomlist)
while life>0:
    guess=input("Guess a letter:").lower()
    if guess in randomlist:
        print("Right")
        for i,x in enumerate(randomlist):
           if x==guess:
            placeholder[i]=x
    else:
        print("Wrong")
        life-=1
    
    print(f"Current word is: {"".join(placeholder)}")

if "_" not in placeholder:
    print("you won")   
else:
    print("you lose")


    