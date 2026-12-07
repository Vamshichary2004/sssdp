def avg(*a):
    s=0
    for x in a:
        s=s+x
    n=s/len(a)
    return n
a=eval(input('enter any tuple : '))
print(f'avg of tuple elements are : {avg(*a)}')
        
