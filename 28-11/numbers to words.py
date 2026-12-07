a=['','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighten','nineteen']
b=['','','twenty','thirty','fourty','fivty','sixty','seventy','eighty','ninety']
s=''
def words(n,units):
    global s
    if n>0:
        if n<20:
            s=s+a[n]+' '
        else:
            s=s+b[n//10]+' '+a[n%10]+' '
        s=s+units+' '
n=int(input('enter any number max(999999999) :'))
words(n//10000000,'crores')
words(n//100000%100,'lakhs')
words(n//1000%100,'thousands')
words(n//100%10,'hundreds')
words(n%100,'')
if(n==0):
    s='zero'
print(s.strip())
