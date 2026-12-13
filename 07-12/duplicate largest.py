def duplicate_largest(n):
    b=[]
    x=max(n)
    for i in range(len(n)):
        if n[i]==x:
            b.append(i)
    return b
n=eval(input('enter any list : '))
c=duplicate_largest(n)
print('indexes : ',c)
print('no of element repeated : ',len(c))
        
