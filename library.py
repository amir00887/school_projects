
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32


def sum_numbers(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total



def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result



def palindrome(n):
    if str(n) == str(n)[::-1]:
        return True
    else:
        return False



def fibonacci(n):
    a = 0
    b = 1

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b




def is_prime(n):
    for i in range(2, n):
        if n%i==0:
            return False
    return True 
     

def prime_numbers(f,n):
    for i in range(f,n):
        if is_prime(i):
            print(i)