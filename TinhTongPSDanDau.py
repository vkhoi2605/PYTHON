for t in range(int(input())):
    n = int(input())
    s = 0
    sign = 1
    if n % 2 == 0:
        start = 2
    else:
        start = 1
    for i in range(start, n + 1, 2):
        s += sign / i
        sign *= -1
    print(f"{s:.5f}")