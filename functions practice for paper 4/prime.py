def prime(n):
    l=[]
    for i in range(1,n+1):
        if(i%2!=0):
            l.append(i)
    return l
n=eval(input('enter any number : '))
l=prime(n)
print(l)
