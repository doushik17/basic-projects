a=int(input('enter your height '))
b=int(input('enter your age '))
bill = 0
if a>=120:
    print('u can ride')
    if b<=10:
        bill = 3
        print('the ticket price is $3')
    elif 10<b<=18:
        bill = 4
        print('the ticket price is $4')
    else:
        bill = 5
        print('the ticket price is $5')

    x=input('otha photo venuma da . if u want type y else n.')
    if x=='y':
        bill += 3
    else:
        bill = bill
    print(f"the total bill is ${bill}")
        

else:
    print('you cant ride lil nigga')