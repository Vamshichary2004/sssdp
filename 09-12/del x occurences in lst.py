def del_x_occurance(a,x):
    b=[]
    for i in a:
        if i!=x:
            b.append(i)
    return b
a=eval(input('enter any list : '))
while True:
    x=int(input('enter any number present in list : '))
    a=del_x_occurance(a,x)
    print(f'list after {x} deletion : {a}')
    ch=input(' would you like to enter another number (y/n) ')
    if ch in 'Nn':
        break
print('end')
    
