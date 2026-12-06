
# books = ["tarahsite","farsi","zaban"]
# books.append("tolidmohtava")
# books.remove("farsi")

def dagreee(point):
    while True :
        print("welcome to total point")
        point = float(input("nomre ra vared konid : "))
        print(f'your point is : {point} ')
        if 0 < point < 10 :
            print(f'your 10point is (bad)')
        elif 10 < point < 14 :
            print(f'your point is (motavaset) ')
        elif 14 <= point < 17 :
            print(f'your point is (khob)  ')
        elif 17 <= point < 20 :
            print(f'your point is (Great)  ')
        else:
            print("input eror")
        y = input("do you want to exit? y/n : ")
        if y == "y" :
            break
        
# for i in range(8,-1,-2):
#     print(i)

# for i in range(98,8,-2):
#     print(i)

def square(a: int):
    return a**2

def even_odd (a):
    return "even" if a % 2 == 0 else "odd"

import random
massages = ["keep going", "you can do it","never give up"]
print(random.choice(massages))