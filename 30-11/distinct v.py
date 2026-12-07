def distinct_vowels(n):
    a='AEIOU'
    b=n.upper()
    c=''
    for i in b:
        if i in a and i not in c:
            c=c+i+''
    return c
n=input('enter any string : ')
print('distinct vowels are : ',distinct_vowels(n))
