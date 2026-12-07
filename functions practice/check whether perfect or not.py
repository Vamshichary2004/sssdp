def perfect(n):
    sum=0
    i=1
    while(i<n):
        if(n%i==0):
            sum=sum+i
        i=i+1
    if(sum==n):
        return 'perfect number'
    else:
        return 'not a perfect number'
'''
enter any number:14
not a perfect number

=========================================== RESTART: C:/Users/vamshi chary/OneDrive/sssdp/functions practice/check whether perfect or not.py ===========================================
enter any number:6
perfect number
'''
