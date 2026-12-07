def binary_decimal(n):
    binary=''
    while n>0:
        r=n%2
        binary=str(r)+binary
        n=n//2
    return binary
n=int(input('enter any number : '))
print(f'binary number of {n} is {binary_decimal(n)}')
    
