n=int(input('enter anu number : '))
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact
for i in range(n+1):
    print(f'factorial of {i}!= {factorial(i)}')

'''
enter anu number : 5
factorial of 0!= 1
factorial of 1!= 1
factorial of 2!= 2
factorial of 3!= 6
factorial of 4!= 24
factorial of 5!= 120
'''
    

        
