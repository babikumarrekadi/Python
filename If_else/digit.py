ch=input('enter a charater :')
if len(ch)!=1 :
    print('invalid')
elif ch.isalpha() :
    print('alphabet')
elif ch.isdigit() :
    print('Digit')
else :
    print('special')














'''ch=input('enter any character')
if ch=='':
    print('invalid')
elif len(ch)>1 :
    print('invalid')
else :
    if ch>='A' and ch<='Z' or ch>='a' and ch<='z' :
        print('alphabet')
    elif ch>='0' and ch<='9' :
        print('digit')
    else :
        print("special character") '''
