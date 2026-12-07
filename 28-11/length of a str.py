def lent(n):
    s=0
    for i in n:
        s=s+1
    return s
n=eval(input('enter any string : '))
print('length : ',lent(n))
