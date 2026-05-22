price = float(input('Nhập đơn giá: '))
amount = int(input('Nhập số lượng: '))
total_price = price * amount

if total_price >= 1000000: 
    print(f'Số tiền khách phải thanh toán: {total_price * 0.9}')
else: 
    price(f'Số tiền khách phải thanh toán: {total_price}')