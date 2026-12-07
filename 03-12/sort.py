def sort(n):
    c=''
    a=sorted(n)
    for i in a:
        if i.isalpha():
            c+=i
    for i in a:
        if i.isdigit():
            c+=i
    return c
n=input('enter anything : ')
print(sort(n))
        
