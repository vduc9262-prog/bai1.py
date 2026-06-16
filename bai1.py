class BankAccount:


    bank_name = "Vietcombank"

    def __init__(self, account_number):
        # Dữ liệu riêng
        self.account_number = account_number
        self.__balance = 0

    def deposit(self, amount):
        self.__balance += amount


    def withdraw(self, amount):
        self.__balance -= amount

    @property
    def balance(self):
        return self.__balance


def create_account():

    global current_account

    while True:

        account_number = input("Nhập số tài khoản 10 chữ số: ").strip()

        if not BankAccount.validate_account_number(account_number):

            print("Số tài khoản không hợp lệ!")
            print("Số tài khoản phải gồm đúng 10 chữ số.")
        else:
            break

    account_name = input("Nhập tên chủ tài khoản: ")

    current_account = BankAccount(account_number,account_name)

    print("Mở tài khoản thành công!")
    print(f"Số tài khoản: {current_account.account_number}")
    print(f"Tên chủ tài khoản: {current_account.account_name}")


def view_account():

    if current_account is None:

        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    current_account.display_info()


def transaction():

    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        return

    print("1. Nạp tiền")
    print("2. Rút tiền")

    choice = input("Chọn loại giao dịch (1-2): ")

    try:
        amount = int(input("Nhập số tiền giao dịch: ") )
    except ValueError:
        print("Số tiền không hợp lệ!")
        return

    if choice == "1":
        current_account.deposit(amount)
    elif choice == "2":
        current_account.withdraw(amount)
    else:
        print("Lựa chọn không hợp lệ")
        return

    print(f"Số dư mới: {current_account.balance:,} VND")


def update_name():

    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản")
        return

    new_name = input("Nhập tên mới: ")

    current_account.account_name = new_name

    print( f"Cập nhật thành công")


def update_fee():

    print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")

    try:
        new_fee = int(input("Nhập phí giao dịch mới: "))

    except ValueError:
        print("Phí giao dịch không hợp lệ!")
        return

    BankAccount.update_transaction_fee(new_fee)

    if new_fee >= 0:
        print(f"Đã cập nhật phí giao dịch ")


def main():

    while True:



        choice = int(input("""===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
Chọn chức năng (1-6):  """))
    
        match choice:
            case 1:
                create_account()
            case 2:
                view_account()
            case 3:
                transaction()
            case 4:
                update_name()
            case 5:
                update_fee()
            case 6:
                print("Cảm ơn bạn đã sử dụng ")
                break
            case _:
                print("Lựa chọn không hợp lệ")
main()