def sod(n):
    s=0
    while n>0:
        r=n%10
        s=s+r
        n=n//10
    return s
def repeat_sod(n):
    while n>9:
        n=sod(n)
    return n
n=int(input('enter any number:'))
print('single digit number:',repeat_sod(n))
