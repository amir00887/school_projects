num = int(input("enter number:"))
o = 0

for i in range(5):
    a = num % 10
    o = o * 10 + a
    num = num // 10

print(o)