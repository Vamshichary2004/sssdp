import math

def perfectsquare(n):
    i=int(math.sqrt(n))
    if i*i==n:
        return f'Perfect square because {i}^2 = {n}'
    else:
        return 'Not a perfect square'

n=int(input('enter any number: '))
print(perfectsquare(n))

