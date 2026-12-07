def prime(n):
    for i in range(1,n):
        if i%2==0:
            return 'prime number'
        else:
            return 'not a prime number'
if __name__=='__main__':
    n=eval(input('enter any number : '))
    print('number of prime divisors : ',prime(n))

