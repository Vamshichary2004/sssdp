def time(n):
    c=0
    a=n.split(':')
    a[0],a[1],a[2]=int(a[0]),int(a[1]),int(a[2])
    if((a[0]>0 and a[0]<24) and (a[1]>0 and a[1]<60) and (a[2]>0 and a[2]<60)):
        c+=a[0]*3600+a[1]*60+a[2]
    return c
n=input('enter anything : ')
print(time(n))
    
