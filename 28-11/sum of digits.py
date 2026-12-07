def sod(n):
    s=0
    for i in range(len(n)):
        s=s+int(n[i])
    return s
n=(input('enter any number'))
print('sum of digits : ',sod(n))
