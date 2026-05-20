money = int(input("Nhập số tiền hóa đơn ban đầu: "))

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")

if money >= 0 and money < 500_000:
    print("Số tiền được giảm giá: 0 VND")
    print(f"Tổng số tiền khách phải trả: {money} VND")
else:
    print(f"Số tiền được giảm giá: {money * 0.1} VND")
    print(f"Tổng số tiền khách phải trả: {money * 0.9} VND")
