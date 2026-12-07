def armstrong(n):
    temp=n
    count=len(str(n))
    sum=0
    while n>0:
        r=n%10
        sum=sum+(r**count)
        n=n//10
    if sum==temp:
        return 'arm strong'
    else:
        return 'not armstrong'

