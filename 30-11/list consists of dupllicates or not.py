n=eval(input('enter list of elements : '))
s=set(n)
def has_duplicates(n):
    if len(n)!=len(s):
        return 'true'
    else:
        return 'false'
print('output :',has_duplicates(n))
    
