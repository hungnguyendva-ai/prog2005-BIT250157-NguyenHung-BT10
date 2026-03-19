password = ""
while password != "python123":
    try:
         password = input("Nhập mật khẩu:  ")
         print("Mật khẩu hợp lệ")
    except:
        print("Mật khẩu không hợp lệ")