rock="✊ ROCK"
paper="📄 PAPER"
scissor="✂️ SCISSORS"
a=int(input("Whats your choice? 0 for rock,1 for paper,2 for scissors ")) 
choices=[rock,paper,scissor]
print(choices[a])
if a<0 or a>2:
    print("choose the correct number.")
import random

b=random.randint(0,3)
print(choices[b])
if a == b:
    print("It's a DRAW 😐")
elif (a == 0 and b == 2) or (a == 1 and b == 0) or (a == 2 and b == 1):
    print("You WIN! 🥳🔥")
else:
    print("Computer WINS! 💀")


x="☠️ GAME OVER ☠️"
print(x)
 