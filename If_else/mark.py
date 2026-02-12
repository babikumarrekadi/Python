tel = float(input('Enter Telugu marks: '))
hin = float(input('Enter Hindi marks: '))
eng = float(input('Enter English marks: '))
mat = float(input('Enter Math marks: '))
sic = float(input('Enter Science marks: '))
if not 0<=tel<=100 and 0<=hin<=100 and 0<=eng<=100 and 0<=mat<=100 and 0<=sic<=100:
    print("Invalid marks enter") 
elif tel<35 or hin<35 or eng<35 or mat<35 or sic<35:
    print('You are FAIL, because you are fail one or more subjects')
else:
    tot=tel+hin+eng+mat+sic
    avg = (tot / 500) * 100
    print('Total Marks=',tot,'\n Percentage=',avg)
    if avg>=90 :
        print('A')
    elif avg>=80 :
        print('B')
    elif avg>=70 :
        print('C')
    elif avg>=60 :
        print('D')
    else :
        print("fail")


