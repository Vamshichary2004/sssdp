def reverse(n):
    rev=0
    while n>0:
        r=n%10
        rev=rev*10+r
        n=n//10
    return rev
def palindrome(n):
    if n==reverse(n):
        return 'palindrome'
    else:
        return 'notpalindrome'
n=int(input('enter any number:'))
print('reversed number:',reverse(n))
print('palindrome or not:',palindrome(n))

'''
enter any number:246
reversed number: 642
palindrome or not: notpalindrome
'''
    
    
        
