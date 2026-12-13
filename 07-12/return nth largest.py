def nth_largest(a,n):
    b=[]
    i=1
    try:
        while i<=n:
            x=max(a)
            b.append(x)
            a.remove(x)
            i+=1
        return min(b)
    except:
        return 'Nth largest element does not exist'
while True:
    a=eval(input('enter any list : '))
    n=int(input('enter n number : '))
    c=nth_largest(a,n)
    print('nth largest element : ',c)
    ch=input('would you like to enter again (y/n) : ')
    if ch in 'Nn':
        break
print('end')
