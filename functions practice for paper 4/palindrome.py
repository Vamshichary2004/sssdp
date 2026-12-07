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
        return 'not'
n=int(input('e'))
print(palindrome(n))
