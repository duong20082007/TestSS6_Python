password = "123456" 
max_count = 3
count = 0

while count < max_count:
    user_input = input("Vui lòng nhập mật khẩu: ")
    
    if user_input == password:
        print("Đăng nhập thành công!")
        break
    else:
        count += 1
        if count < max_count:
            print("Mật khẩu sai, vui lòng nhập lại!")
        
if count == max_count:
    print("Tài khoản đã bị khóa!")