import math
def cos(x,n):
    s=0
    for i in range(n):
        s=s+((-1)**i)*x**(2*i)/math.factorial(2*i)
    return s
x=int(input('enter cos degrees : '))
n=int(input('enter no of terms : '))
x=math.radians(x)
print(f'cos{n}={cos(x,n):.2f}')
