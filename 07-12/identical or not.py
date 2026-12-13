def identical(n):
    if len(n)==n.count(n[0]):
        return 'all elements are identical'
    else:
        return 'all elements are not identical'
n=eval(input('enter any list : '))
print(identical(n))
