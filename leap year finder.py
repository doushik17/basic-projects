x=int(input('Enter the year:'))
if x%4==0:
    if x%100!=0:
        print('The given year is leap year.')
    else:
        print('The given year is not a leap year')
else:
    print('The given year is not a leap year')
print('All done!!!!!!')