for t in range(int(input())):
    n = int(input())
    start = 2
    if n % 2 == 1:
        start = 1
    s = 0
    for i in range(start, n + 1, 2):
        s += float(1 / i)
    print(format(s, ".6f"))