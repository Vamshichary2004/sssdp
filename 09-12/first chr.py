def firstcr(n):
    b=[]
    for x in n:
        c=x[0].upper()
        b.append(c)
    return b
n=eval(input('enter any list : '))
print(firstcr(n))
