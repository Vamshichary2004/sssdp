def sorted(a):
    b=[]
    while len(a)!=0:
        x=min(a)
        b.append(x)
        a.remove(x)
    return b
a=eval(input('enter any list : '))
c=sorted(a)
print('sorted list : ',c)
    
