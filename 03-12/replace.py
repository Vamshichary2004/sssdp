def replace(n):
    a=n[0]
    c=a+n[1:].replace(a,'*')
    return c
n=input('enter any str : ')
print(replace(n))
    
        
