import math
def ncr(n,r):
    a=math.factorial(n)//(math.factorial(r)*(math.factorial(n-r)))
    return a
def npr(n,r):
    b=math.factorial(n)//math.factorial(n-r)
    return b

