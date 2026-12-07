from prime import prime
def primenumber(n):
    l=[]
    for i in range(n):
        if n[i]%2!=0:
            l.append(n[i])
    return 1
n=input('enter any number : ')
print(primenumber(n))
