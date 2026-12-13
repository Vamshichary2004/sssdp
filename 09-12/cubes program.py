def cube(n):
    b=[x**3 for x in range(1,n+1) if x%2==0]
    return b
n=eval(input('enter any number : '))
print(cube(n))
