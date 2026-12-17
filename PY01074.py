from math import *

ans = 0
for t in range(int(input())):
    n = int(input())
    for i in range(2, int(sqrt(n)) + 1):
        while n % i == 0:
            ans += i
            n /= i
    if n > 1:
        ans += n
print(int(ans))