def max_count(n):
    s=set(n)
    m=''
    c=0
    for i in s:
        if n.count(i)>c:
            c=n.count(i)
            m=i
    return m
n=input('enter any number : ')
print(max_count(n))
