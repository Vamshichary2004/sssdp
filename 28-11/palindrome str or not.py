def palindrome(n):
    s=''
    for i in range(-1,-1-len(n),-1):
        s=s+n[i]
    if(s==n):
        return 'true'
    else:
        return 'false'
n=eval(input('enter any string : '))
print(palindrome(n))
    
