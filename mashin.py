def calc(a,b,o):
    if o=="+":
        print(a+b)
    elif o=="-" :
        print(a-b)
    elif o=="/" :
        print(a/b) 
    elif o=="*" :
        print(a*b)       

a=True
while a:
    n1=int(input("enter number1:")) 
    n2=int(input("enter number2:"))
    o=(input("oprate:"))
    if o==".":
        a=False
    calc(n1,n2,o)                 