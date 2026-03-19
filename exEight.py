def bubble_sort(arr):
    n = len(arr)
    o = 1
    for i in range(n):
        swapped = False
        for j in range(0, n - i -1):
            if arr[j] < arr[j +1]:
                arr[j], arr[j +1] = arr[j +1], arr[j]
                print(f"Bước thứ {o}:")
                print(arr)


                o = o+1            
                swapped = True
        if not swapped:
            break

l1 = input("Nhập chuỗi 1: ")
l2 = input("Nhập chuỗi 2: ")
l3 = input("Nhập chuỗi 3: ")
l4 = input("Nhập chuỗi 4: ")
l5 = input("Nhập chuỗi 5: ")
tong = [int(len(l1)), int(len(l2)), int(len(l3)), int(len(l4)), int(len(l5)) ]
print()
bubble_sort(tong)
print(tong)

