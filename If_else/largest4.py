a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))
e = int(input("Enter fifth number: "))


# Start comparing numbers using if-else logic
if a>b :
    if a>c :
        if a>d :
            if a>e :
                larg=a
            else :
                larg=e
        else :
            if d>e :
                larg=d
            else :
                larg=e
    else :
        if c>d :
            if c>e :
                larg=c
            else :
                larg=e
        else :
            if d>e :
                larg=d
            else :
                larg=e
else :
    if b>c :
        if b>d :
            if b>e :
                larg=b
            else :
                larg=e
        else :
            if d>e :
                larg=d
            else :
                larg=e
    else :
        if c>d :
            if c>e :
                larg=c
            else :
                larg=e
        else :
            if d>e :
                larg=d
            else :
                larg=e

print('The largest number among ', a ,',', b ,',', c ,',', d ,',', e ,' is ',larg)
