def rev_each_wrd(n):
    c=''
    a=n.split(':')
    for i in a:
        c+=n[::-1]
    return c
n=input('enter anything :')
print(rev_each_wrd(n))
