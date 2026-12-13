def nested_list(a):
    b=[]
    for i in a:
        if i[0] not in b:
            b.append(i[0])
    c=[]
    for i in b:
        d=[]
        for j in a:
            if j[0]==i:
                d.append(j)
        c.append(d)
    return c
a=eval(input('enter any nested list : '))
print(nested_list(a))
    
