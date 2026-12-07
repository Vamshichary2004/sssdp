def first_last(n):
    c = ''
    if len(n) >= 4:
        c = n[:2] + n[-2:]
    return c

n = input('enter str: ')
print(first_last(n))
