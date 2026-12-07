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
