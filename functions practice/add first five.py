def add(x,n):
    s=0
    for i in range(n):
        s=s+((-1)**i)*(2*i**(0))/2*i
    return s
x=int(input('enter any number : '))
n=int(input('enter no of terms : '))
print(f'sum of first {n} terms : {add(x,n)}')
