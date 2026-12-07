def perfect(n):
    s=0
    for i in range(n):
        s=s+i
        q=n%s
    if q==0:
         return 'perfect'
    else:
         return 'not'
n=int(input('enter'))
print(perfect(n))


        
        
