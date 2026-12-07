def gcd(a,b):
    while b!=0:
        r=a%b
        a=b
        b=r
    return a
def lcm(a,b):
    q=a*b//gcd(a,b)
    return q
a=int(input('enter value a : '))
b=int(input('enter value b : '))
print('GCD : ',gcd(a,b))
print('LCM : ',lcm(a,b))

'''
enter value a : 12
enter value b : 15
GCD :  3
LCM :  60
'''
