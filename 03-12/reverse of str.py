def rever(n):
    c=''
    for i in range(1,len(n)+1):
        c+=n[-i]
    return c
n=input('enter any thing : ')
print(rever(n))
