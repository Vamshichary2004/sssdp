def remove_duplicates(n):
    b=[]
    for i in n:
        if n.count(i)==1:
            b.append(i)
    return b
n=eval(input('enter any list : '))
print(remove_duplicates(n))
