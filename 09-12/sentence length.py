def sentlen(n):
    a=[]
    b=n.split(' ')
    for i in b:
        a.append([i.upper(),len(i)])    
    return a
n=input('enter a string : ')
print(sentlen(n))
