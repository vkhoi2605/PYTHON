from math import *

def isPrime(n):
    for i in range(2, int(sqrt(n)) + 1):
        if n % i == 0:
            return False
    return n > 1

for t in range(int(input())):
    n = input()
    dau = n[:3:]
    cuoi = n[-3::]
    if isPrime(int(dau)) and isPrime(int(cuoi)):
        print("YES")
    else:
        print("NO")