def transpose(n):
    b=[]
    for i in range(3):
        c=[]
        for j in range(2):
            c.append(n[j][i])
        b.append(c)
    return b
n=[10,20,30],[40,50,60]
print(transpose(n))
        
