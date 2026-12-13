def concatt(a,b):
    c=[x+y for x in a for y in b]
    return c
a=input('any str :')
b=input('any str :')
print(concatt(a,b))
