from math import *

def isPrime(n):
    for i in range(2, int(sqrt(n)) + 1):
        if n % i == 0:
            return False
    return n > 1

for t in range(int(input())):
    s = input()
    ck = True
    for i in range(len(s)):
        if isPrime(i) != isPrime(int(s[i])):
            ck = False
    if ck:
        print("YES")
    else:
        print("NO")