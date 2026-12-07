import math
def gcd(n):
    a=0
    for i in range(len(n)):
        a=a+i
    return math.gcd(a)
n=eval(input('enter any number : '))
print(gcd(n))
        
        
        
