print("welcome to python pizza delivery!!")
size=input("WHAT SHOULD BE THE SIZE OF THE PIZZA? S OR M OR L")
cheese=input("want extra cheese ? Y OR N")
pepperoni=input("want pepperoni? Y OR N")
bill=0
if size == 'S':
    bill += 4
elif size == 'M':
    bill += 5
else:
    bill += 6
if cheese=='Y':
    bill+=3
if pepperoni=='Y':
    bill+=2
print(f"the total bill is ${bill}")