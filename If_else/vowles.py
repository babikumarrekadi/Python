ch=input('enter any character : ')
if len(ch)!=1:
    print('invalid')
elif not ch.isalpha() :
    print('Is not alphabet')
else :
    ch=ch.lower()
    if ch in ('a','e','i','o','u') :
        print(' vowel')
    else :
        print("consonent")












'''ch=input('enter any character : ')
if ch=="" :
    print('invalid input')
elif ch[0]=='' :
    print('invalid input')
elif (ch>='A' and ch<='Z') or (ch>='a' and ch<='z') :
    if ch>='A' and ch<='Z' :
        smch=chr(ord(ch)+32)
    else :
        smch=ch
    if smch=="a" or smch=="e" or smch=="i" or smch=="o" or smch=="u" :
        print(' it is a vowel')
    else :
        print("it is a consodnent")
else :
    print('it is not a alphabet')'''



