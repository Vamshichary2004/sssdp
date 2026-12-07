from primee import prime
def prime_divisors(n):
    c=[]
    f=0
    for i in range(1,n):
        if n%i==0 and n//2+i==0:
            c.append(i)
            f+=1
    return c,f
       
n=int(input('enter any number : '))
x,y=prime_divisors(n)
print('prime divisors : ',x)
print('number of prime divisors : ',y)
