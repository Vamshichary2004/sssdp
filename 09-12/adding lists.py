def add_list(a,b):
    c=[]
    for i in range(min(len(a),len(b))):
        c.append(a[i]+b[i])
    return c
a=eval(input('enter a list :'))
b=eval(input('enter b list :'))
print(add_list(a,b))
                 
