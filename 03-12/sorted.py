def sort(n):
    c=''
    a=sorted(n)
    for i in range(len(a)):
        c=c+a[i]
    return c
n=input('enter anything :')
print(sort(n))
