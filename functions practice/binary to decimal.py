def decimal_binary(n):
    i=0
    d=0
    while(n>0):
        r=n%10
        d=d+(r*(2**i))
        if(r>2):
            return 'invalid binary number'
        i+=1
        n=n//10
    return d
n=int(input('enter any number : '))
print(f'decimal number for{n} is {decimal_binary(n)}')
