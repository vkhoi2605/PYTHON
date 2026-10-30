from math import *

def solve(n):
    x = n[len(n) - 4::]
    if isPrime(int(x)):
        return 'YES'
    return 'NO'

def isPrime(n):
    for i in range(2, int(sqrt(n)) + 1):
        if n % i == 0:
            return False
    return n > 1

for t in range(int(input())):
    n = input()
    print(solve(n))