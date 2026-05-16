s = input("Nhập một số thập phân: ")
s = s.replace('"', '').replace('“', '').replace('”', '')
b = bool(int(s))
print("Giá trị boolean sau khi chuyển đổi là:", b)