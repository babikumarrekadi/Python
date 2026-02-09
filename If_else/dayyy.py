a=input('enter any day :')
a=a.lower()
if a== 'saturday' or a=='sunday' :
    print(a, 'is a weekend')
elif a=='monday' or a=='tuesday' or a=='wednesday' or a=='thursday' or a=='friday' :
    print(a,'is a weekday')
else :
    print('Invalid data')