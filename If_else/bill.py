past=int(input('Enter the past meter reading : '))
present=int(input('Enter the present meter reading'))
unit=present-past
if unit <=100 :
    bill=unit*1.5
elif unit <=200 :
    bill=(100*1.5)+((unit-100)*2.5)
elif unit <=300 :
    bill=(100*1.5)+(100*2.5)+((unit-200)*4)
else :
    bill=(100*1.5)+(100*2.5)+(100*4)+((unit-300)*6)
print('For the ', unit ,' the bill is :',bill)