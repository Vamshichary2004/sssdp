def split(n):
    a=0
    c=n.split('+')
    for i in range(1,len(c)):
        a=a+int(c[i])
    return a
n=input('enter anything : ')
print(split(n))
