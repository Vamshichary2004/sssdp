def concat(a,b):
    c=''
    c+=b[:2]+a[2:]+' '+a[:2]+b[2:]+''
    return c
a=input('enter a str :')
b=input('enter a str :')
print(concat(a,b))
