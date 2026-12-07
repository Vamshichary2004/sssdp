def odd(n):
    even=''
    odd=''
    for i in range(len(n)):
        if i%2==0:
            even=even+n[i]
        else:
            odd=odd+n[i]
    return even,odd
n=input('enter any string : ')
even,odd=odd(n)
print('even : ',even)
print('odd : ',odd)

            
        
