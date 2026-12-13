def closer_to_sunna(n):
    b=[]
    for i in n:
        if i!=0:
            b.append(i)
    b.sort(key=abs)
    return b[0:2]
n=eval(input('enter any list : '))
print(closer_to_sunna(n))
