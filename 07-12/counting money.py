#how to count money with notes
a=[500,200,100,50,20,10,5,2,1]
def count_money(n):
    b=[]
    for i in a:
        c=n//i
        b.append(c)
        n=n%i
    return b
n=int(input('enter any number : '))
b=count_money(n)
for i in range(len(a)):
    if b[i]!=0:
        print(f'{a[i]} - {b[i]}')

    
