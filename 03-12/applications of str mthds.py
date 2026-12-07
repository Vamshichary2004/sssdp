def f1(a):
    if len(a)<3:
        return a
    elif a.endswith('ing'):
        return a+'ly'
    else:
        return a+'ing'
a=input('enter anything : ')
print(f1(a))
