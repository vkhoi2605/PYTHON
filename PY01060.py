for t in range(int(input())):
    n = input()
    tich = 1
    tong = 0
    for i in range(len(n)):
        if i % 2 == 0:
            if n[i] != '0':
                tich *= int(n[i])
        else :
            tong += int(n[i])
    print(tich, ' ', tong)