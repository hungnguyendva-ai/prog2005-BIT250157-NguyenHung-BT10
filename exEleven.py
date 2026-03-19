while True:
    print("Bài tập chương 1")
    print("1. Bài 1")
    print("2. Bài 2")
    print("3. Bài 3")
    print("4. Thoát")

    try:
        a = input("Nhập lựa chọn từ 1-4: ")
        if a  =="1":
            print()
            print("Đây là nội dung bài 1")
            print()
        elif a =="2":
            print()
            print("Đây là nội dung bài 2")
            print()
        elif a =="3":
            print()
            print("Đây là nội dung bài 3")
            print()
        elif a =="4":
            print()
            print("Đang thoát...")
            print()
            break

    except:
        print("Lựa chọn không hợp lệ xin hãy chọn lại")