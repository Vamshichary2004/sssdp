def transposee(n):
    a=[]
    for i in range(0,3):
        b=[]
        for j in range(0,2):
            b.append(n[j][i])
        a.append(b)
    return a
n=eval(input('enter nested list : '))
print(transposee(n))
