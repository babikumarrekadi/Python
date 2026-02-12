cp=float(input('Enter the cost price'))
sp=float(input('Enter the selling price'))
if sp > cp :
    pt=sp-cp
    per=(pt/cp)*100 
    print('profit = ',pt)
    print('profit percentage =',per)
elif sp < cp :
    pt
    per=(pt/cp)*100
    print('loss = ',pt)
    print('loss percentage =',per)
else :
    print('No loss and No profit')
    


