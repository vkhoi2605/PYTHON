for t in range(int(input())):
    check = False
    n = input()
    tong = 0
    tich = 1
    for i in range(len(n)):
        if i % 2 == 0:
            tong += int(n[i])
        else :
            if n[i] != '0' :
                check = True
                tich *= int(n[i])
    if not check:
        tich = 0
    print(tong, ' ', tich)