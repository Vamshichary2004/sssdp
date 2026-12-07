def armstrong(n):
    temp=n
    count=len(str(n))
    sum=0
    while n>0:
        r=n%10
        sum=sum+(r**count)
        n=n//10
    if sum==temp:
        return 'arm strong'
    else:
        return 'not armstrong'

'''
enter any number:153
arm strong

============================================= RESTART: C:/Users/vamshi chary/OneDrive/sssdp/functions practice/finding armstrong or not.py =============================================
enter any number:123
not armstrong
'''
        
