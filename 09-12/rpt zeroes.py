def rpt(a,b):
    c=[]
    for i in range(1,a+1):
        c.append([0]*b)
    return c
a=eval(input('enter any list : '))
b=eval(input('enter any list : '))
print(rpt(a,b))
