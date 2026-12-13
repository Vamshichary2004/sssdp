def concat(a,b):
    c=[]
    for x in a:
        for y in b:
            c.append(x+y)
    return c
a=input('any str :')
b=input('any str :')
print(concat(a,b))
    
