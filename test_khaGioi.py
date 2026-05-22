total_product = 0
total_box = 0

while True:
    box_quantity = int(input("Nhập số lượng sản phẩm trong thùng: "))
    
    if box_quantity == 0:
        print("Đã kết thúc quá trình nhập.")
        break
    elif box_quantity < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
    else:
        total_product += box_quantity
        total_box += 1
        print(f"Thùng hợp lệ thứ {total_box} đã được ghi nhận.")
        
print(f"Tổng số thùng hàng hợp lệ đã đếm: {total_box}")
print(f"Tổng số lượng sản phẩm thu được: {total_product}") 