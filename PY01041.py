def solve(s):
    if len(s) < 3:
        return 'NO'
    check = True
    for i in range(1, len(s)):
        if check and s[i] <= s[i - 1]:
            check = False
        elif not check and s[i] >= s[i - 1]:
            return 'NO'
    return 'YES'

for t in range(int(input())):
    s = input()
    print(solve(s))