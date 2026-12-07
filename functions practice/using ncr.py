from ncr import ncr
def pascal(n):
    for i in range(n):
        print(' '*(n-i),end='')
        for j in range(i+1):
            print(f'{i}c{j}',end=' ')
        print()
n=int(input('enter anu number : '))
pascal(n)

