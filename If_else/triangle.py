ang1=int(input('Enter 1 angle : '))
ang2=int(input('Enter 2 angle : '))
ang3=int(input('Enter 3 angle : '))
if ang1!=0 and ang2!=0 and ang3!=0 and ang1+ang2+ang3 == 180 :
    if ang1==60 and ang2==60 and ang3==60 :
        print('Equilateral Triangle')
    elif ang1==ang2 or ang2==ang3 or ang3==ang1 :
        print('Isosceles Triangle')
    else :
        print('Scalene Triangle')
else :
    print('Invalid Triangle')