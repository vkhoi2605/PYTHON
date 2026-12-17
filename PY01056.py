from math import *

def check(s):
    for i in range(len(s)):
        if i % 2 != int(s[i]) % 2:
            return 'NO'
    n = sum(int(i) for i in s)
    for i in range(2, int(sqrt(n)) + 1):
        if n % i == 0:
            return 'NO'
    return 'YES' if n > 1 else 'NO'

for i in range(int(input())):
    print(check(input()))