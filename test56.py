def sum(a,b):
     return a+b

def sqr (a):
     return a*a


def checkj(m):
    p=0
    n=m
    while n>0:
        a=n%10
        p=p+a
        n=n//10
    if m%p==0:
        return True
    else:
        return False 
