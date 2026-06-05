atm_vault_balance = 50000000
user_account_balance = 10000000

def display_balances():
    """ ham nay de in ra so du cua khach voi so du cua atm """
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print("Tài khoản của bạn:", f"{user_account_balance:,}", "VND")
    print("(Debug) Tiền mặt trong ATM:", f"{atm_vault_balance:,}", "VND")

def deposit_money(amount):
    """ ham nay de nạp tien vao tai khoan cua minh """
    global user_account_balance
    global atm_vault_balance
    
    user_account_balance = user_account_balance + amount
    atm_vault_balance = atm_vault_balance + amount
    return True

def check_withdrawal_rules(amount):
    """ ham nay de kiem tra cac dieu kien xem duoc rut tien ko """
    fee = 1100
    total_deduction = amount + fee
    
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
        
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
        
    return "OK"

def execute_withdrawal(total_deduction, amount_to_dispense):
    """ ham nay de thuc hien tru tien khi rut thanh cong """
    global user_account_balance
    global atm_vault_balance
    
    user_account_balance = user_account_balance - total_deduction
    atm_vault_balance = atm_vault_balance - amount_to_dispense

while True:
    print("\n============= SMART ATM =============")
    print("1. Xem số dư")
    print("2. Nạp tiền")
    print("3. Rút tiền")
    print("4. Kết thúc giao dịch")
    print("=====================================")
    
    choice = input("Vui lòng chọn giao dịch (1-4): ").strip()
    
    match choice:
        case "1":
            display_balances()
            
        case "2":
            print("--- NẠP TIỀN ---")
            try:
                amount = int(input("Nhập số tiền muốn nạp: "))
                if amount <= 0:
                    print("Số tiền không hợp lệ")
                else:
                    if deposit_money(amount) == True:
                        print("Giao dịch thành công! Số dư tài khoản hiện tại:", f"{user_account_balance:,}", "VND.")
            except ValueError:
                print("Lỗi: Bạn phải nhập vào số nguyên!")
                
        case "3":
            print("--- RÚT TIỀN ---")
            try:
                amount = int(input("Nhập số tiền cần rút: "))
                if amount <= 0:
                    print("Số tiền không hợp lệ")
                elif amount % 50000 != 0:
                    print("Số tiền rút phải là bội số của 50,000")
                else:
                    status = check_withdrawal_rules(amount)
                    
                    if status == "INSUFFICIENT_FUNDS":
                        print("Giao dịch thất bại: Số dư tài khoản không đủ.")
                    elif status == "ATM_OUT_OF_CASH":
                        print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                    elif status == "OK":
                        print("Giao dịch đang xử lý...")
                        fee = 1100
                        total_deduction = amount + fee
                        execute_withdrawal(total_deduction, amount)
                        print("Phí giao dịch: 1,100 VND")
                        print("Bạn đã rút thành công", f"{amount:,}", "VND.")
                        print("Số dư tài khoản còn lại:", f"{user_account_balance:,}", "VND.")
            except ValueError:
                print("Lỗi: Bạn phải nhập vào số nguyên!")
                
        case "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 4!")