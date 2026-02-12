year=int(input('Enter the Any Year'))
if year%4==0 and year%100!=0 or year%400==0 :
    if year%100==0 :
        print(year,' Both leap year and Century year')
    else :
        print(year,' is leap year')
else :
    print('Not a leap year')