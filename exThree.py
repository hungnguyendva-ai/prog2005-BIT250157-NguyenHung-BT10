def giai_thua(n):
    if n == 0 or n == 1:
        return n
    return n * giai_thua(n-1)


a = int(input("Nhập số muốn tính giai thừa: "))
print(giai_thua(a))