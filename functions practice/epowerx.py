import math
def e(x,n):
    s=0
    for i in range(n):
        s=s+x**i/math.factorial(i)
    return s
x= int(input('enter x where e^x : '))
n=int(input('enter no of terms : '))
print(f'e^{x}={e(x,n)}')
