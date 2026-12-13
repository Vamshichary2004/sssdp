def nstdlist(n):
    b=[]
    for x in n:
        b.extend(x)
    return b
n=eval(input('enter any list : '))
print(nstdlist(n))
