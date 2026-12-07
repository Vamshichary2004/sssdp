from armstrong import armstrong
n=1000
c=0
for i in range(1,n+1):
    if armstrong(i)=='arm strong':
        print(i,end=' ')
        c+=1
print('no of arms:',c)
