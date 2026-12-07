def even_squares(n):
    l=[]
    for i in range(len(n)):
        if n[i]%2==0:
             l.append(n[i]**2)
    return l
n=eval(input('enter any list : '))
l=even_squares(n)
print(l)
