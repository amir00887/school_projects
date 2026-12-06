a=True
while a:
    b=int(input())
    if b==0:
        a=False
    p=0
    n=b
    while n>0:
         a=n%10
         p=p*10+a
         n=n//10
    print(p)             