def lay_ten_file(link):

    return path.basename(link)

def lay_ten_bai_hat(link):

    ten_file = path.basename(link)
    return path.splitext(ten_file)[0]


path = r"C:\Users\NguyenHungK4\Downloads\Tet.mp3"
print(lay_ten_file(path))    
print(lay_ten_bai_hat(path)) 
