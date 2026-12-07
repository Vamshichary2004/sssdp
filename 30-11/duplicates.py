def has_duplicates(n):
    a=set(n)
    if len(a)==len(n):
        return 'true'
    else:
        return 'false'
n=eval(input('enter any number : '))
print(has_duplicates(n))
    
    
