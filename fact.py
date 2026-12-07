def fact(n):
    c=0
    l=len(str(n))
    for i in range(1,l-1):
        c=c+i*l[i]
    return c
n=int(input('enter any number : '))
print(fact(n))
