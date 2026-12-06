p=0
n=int(input("enter number:"))
while n>0:
    a=n%10
    p=p*10+a
    n=n//10
print(p)      