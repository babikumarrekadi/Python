a=float(input('Enter the first number :'))
b=float(input('Enter the second number :'))

but=input('chose one operation among this +,-,*,/')
if but=='+' :
    print('Add is ',a+b)
elif but=='-' :
    print('Sub is ',a-b)
elif but=='*' :
    print('mulp is ',a*b)
elif but=='/' :
    print('Div is ',a/b)
else :
    print('Invalid Operater')
