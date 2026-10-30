from math import *

def isPrime(n):
    for i in range(2, int(sqrt(n)) + 1):
        if n % i == 0:
            return False
    return n > 1

def solve(n):
    if not isPrime(len(n)):
        return 'NO'
    cnt = 0
    for i in n:
        if isPrime(int(i)):
            cnt += 1
    if cnt <= len(n) - cnt:
        return 'NO'
    return 'YES'

for t in range(int(input())):
    n = input()
    print(solve(n))