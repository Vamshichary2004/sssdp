def count_pn(a):
    p=0
    n=0
    z=0
    for i in a:
        if i>0:
            p+=1
        elif i<0:
            n+=1
        else:
            z+=1
    return [p,n,z]
a=eval(input('enter any list :'))
b=count_pn(a)
print('positive indexes :',b[0])
print('negative indexes :',b[1])
print('zero indexes :',b[2])

