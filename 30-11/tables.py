from table import table
import os
def tables(n):
    for i in range(1,n+1):
        table(i)
        os.system('pause')
n=int(input('enter any number : '))
tables(n)
    
    
