def nstdlst(n):
    b=[y for x in n for y in x]
    return b
n=eval(input('enter any list : '))
print(nstdlst(n))
