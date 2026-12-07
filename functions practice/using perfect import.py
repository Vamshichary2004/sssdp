from perfect import perfect
n=int(input('enter any number'))
count=0
for i in range(1,n+1):
    if(perfect(i)=='perfect number'):
        print(i,end=' ')
        count=count+1
print('\nno.of perfect nos:',count)
    
