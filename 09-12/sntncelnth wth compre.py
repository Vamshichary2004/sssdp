def sentl(n):
    a=n.split(' ')
    b=[[x.upper(),len(x)] for x in a]
    return b
n=input('enter a string : ')
print(sentl(n))
