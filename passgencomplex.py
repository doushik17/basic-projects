letters= ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 
 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
num=['0','1','2','3','4','5','6','7','8','9']
symbols=['!','@','#','$','%','^','&','*','()',')']

password=[]
l=int(input("How many letters u want?"))
n=int(input("How many numbera u want?"))
s=int(input("How many symbols u want?"))
import random

for char in range(1,l+1):
    password+=random.choice(letters)
for char in range(1,n+1):
    password+=random.choice(num)
for char in range(1,s+1):
    password+=random.choice(symbols)
random.shuffle(password)
passwordf=""
for char in password:
    passwordf+=char
print(passwordf)


