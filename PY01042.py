def solve(n):
    for i in n:
        if i != '0' and i != '1' and i != '2':
            return 'NO'
    return 'YES'

for t in range(int(input())):
    n = input()
    print(solve(n))