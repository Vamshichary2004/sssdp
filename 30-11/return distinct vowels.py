def vow(n):
    n=n.upper()
    a='AEIOU'
    b=''
    for i in range(len(n)):
        if n[i] in a and n[i] not in b:
            b=b+n[i]
    return b
n=input('enter any string :')
print('output : ',vow(n))
    
            
