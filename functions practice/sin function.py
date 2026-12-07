import math
def sin(x,n):
    s=0
    for i in range(n):
        s=s+((-1)**i)*(x**(2*i+1))/math.factorial(2*i+1)
    return s
x=int(input('enter sin degrees :'))
n=int(input('enter no of terms : '))
x=math.radians(x)
print(f'sin({n})={sin(x,n):.2f}')
