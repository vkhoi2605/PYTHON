for t in range(int(input())):
    n = input()
    tich = 1
    tong = 0
    for i in range(len(n)):
        if i % 2 == 1:
            tong += int(n[i])
        else:
            if n[i] != '0':
                tich *= int(n[i])
    if tong == 0:
        print("INVALID")
    else:
        print(f"{(tich/tong):.6f}")