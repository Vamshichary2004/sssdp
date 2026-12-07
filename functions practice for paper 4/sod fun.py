def sod(n):
    s=0
    while n>0:
        q=n%10
        s+=q
        n=n//10
    return n
n=int(input('enter any number : '))
print('output : ',sod(n))
