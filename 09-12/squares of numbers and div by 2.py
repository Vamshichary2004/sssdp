def square(n):
    b=[i*i for i in range(1,21) if i*i%2==0]
    return b
n=int(input('enter any number : '))
print(square(n))
