print('Welcome to BILL CALCULATOR!!')
x=int(input('Type your total bill'))
a=int(input('how much percentage you like to tip'))
b=int(input('is there a split?If yes,how many members?'))
c= (x*(a/100)+x)/b
print('the amount each person should pay is ',round(c))