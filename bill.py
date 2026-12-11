ten_mon = input("Tên món: ")
don_gia = int(input("Đơn giá: "))
so_luong = int(input("Số lượng: "))
tong = so_luong * don_gia
print(f"Món {ten_mon}: {so_luong} x {don_gia:,} = {tong:,} dong")