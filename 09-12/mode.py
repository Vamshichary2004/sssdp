def mode(a):
    b = set(a)
    c = 0

    for i in b:
        if a.count(i) > c:
            c = a.count(i)
            d = i

    return d

a = eval(input('Enter List : '))
print('Mode :', mode(a))
