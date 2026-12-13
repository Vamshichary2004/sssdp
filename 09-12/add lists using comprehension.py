def addlist(a,b):
    c=[a[i]+b[i] for i in range(min(len(a),len(b)))]
    return c
a=eval(input('enter a list :'))
b=eval(input('enter b list :'))
print(addlist(a,b))
                 
