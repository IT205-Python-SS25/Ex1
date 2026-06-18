# 1. Phân tích và thiết kế giải pháp
# Thiết kế Class (Tính đóng gói):

# Thuộc tính private: __account_number, __account_name, và __balance. Việc để các thuộc tính này là private giúp bảo vệ dữ liệu, tránh việc bị thay đổi tùy tiện từ bên ngoài hệ thống.

# Sử dụng @property: * Dùng @property cho balance để chỉ cho phép đọc dữ liệu số dư từ bên ngoài, ngăn chặn hoàn toàn việc gán lại giá trị trực tiếp.

# Dùng @property kết hợp @setter cho account_name để vừa có thể đọc tên, vừa có thể cập nhật tên nhưng phải đi qua một bộ lọc (loại bỏ khoảng trắng, viết hoa toàn bộ, kiểm tra chuỗi rỗng) để đảm bảo dữ liệu luôn đúng chuẩn.

# Phân biệt Method:

# @staticmethod cho validate_account_number: Hàm này có nhiệm vụ kiểm tra logic của một chuỗi đầu vào độc lập (gồm 10 chữ số). Nó không cần truy cập đến bất kỳ thuộc tính cụ thể nào của đối tượng (self) hay của lớp (cls), do đó sử dụng phương thức tĩnh là hợp lý nhất.

# @classmethod cho update_transaction_fee: Phí giao dịch transaction_fee là một thuộc tính chung của toàn bộ lớp (áp dụng cho mọi tài khoản). Vì vậy, khi cần thay đổi mức phí này, ta phải tương tác với class chứ không phải từng instance, việc dùng @classmethod với tham số cls sẽ đảm bảo đồng bộ phí mới trên toàn hệ thống.

class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.__account_number = account_number
        self.__account_name = account_name.strip().upper()
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, new_name):
        if not new_name or not new_name.strip():
            print("Tên tài khoản không được để trống")
        else:
            self.__account_name = new_name.strip().upper()

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            print(f"Phí giao dịch hiện tại vẫn là {cls.transaction_fee:,} VND")
        else:
            cls.transaction_fee = new_fee

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư mới: {self.balance:,} VND")

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        total_deduction = amount + self.transaction_fee
        if self.__balance < total_deduction:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            print(f"Số dư mới: {self.balance:,} VND")
        else:
            self.__balance -= total_deduction
            print(f"Rút tiền thành công: -{amount:,} VND")
            print(f"Phí giao dịch: {self.transaction_fee:,} VND")
            print(f"Số dư mới: {self.balance:,} VND")

    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {self.bank_name}")
        print(f"Số tài khoản: {self.__account_number}")
        print(f"Tên chủ tài khoản: {self.__account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {self.transaction_fee:,} VND")


def main():
    current_account = None

    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        
        choice = input("Chọn chức năng (1-6): ")

        if choice == '1':
            print("--- MỞ TÀI KHOẢN MỚI ---")
            while True:
                acc_num = input("Nhập số tài khoản 10 chữ số: ")
                if BankAccount.validate_account_number(acc_num):
                    acc_name = input("Nhập tên chủ tài khoản: ")
                    if not acc_name or not acc_name.strip():
                        print("Tên tài khoản không được để trống")
                        continue
                    current_account = BankAccount(acc_num, acc_name)
                    print("Mở tài khoản thành công!")
                    print(f"Số tài khoản: {acc_num}")
                    print(f"Tên chủ tài khoản: {current_account.account_name}")
                    break
                else:
                    print("Số tài khoản không hợp lệ!")
                    print("Số tài khoản phải gồm đúng 10 chữ số.")

        elif choice in ['2', '3', '4']:
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue

            if choice == '2':
                current_account.display_info()

            elif choice == '3':
                print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")
                print("1. Nạp tiền")
                print("2. Rút tiền")
                trans_type = input("Chọn loại giao dịch (1-2): ")
                
                if trans_type in ['1', '2']:
                    try:
                        amount = int(input("Nhập số tiền giao dịch: "))
                        if trans_type == '1':
                            current_account.deposit(amount)
                        else:
                            current_account.withdraw(amount)
                    except ValueError:
                        print("Số tiền nhập vào không hợp lệ.")
                else:
                    print("Loại giao dịch không hợp lệ.")

        elif choice == '4':
            print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
            new_name = input("Nhập tên mới: ")
            old_name = current_account.account_name
            current_account.account_name = new_name
            if current_account.account_name != old_name and new_name.strip():
                print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")

        elif choice == '5':
            print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
            print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
            try:
                new_fee = int(input("Nhập phí giao dịch mới: "))
                if new_fee >= 0:
                    BankAccount.update_transaction_fee(new_fee)
                    print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {BankAccount.transaction_fee:,} VND")
                else:
                    BankAccount.update_transaction_fee(new_fee)
            except ValueError:
                print("Vui lòng nhập mức phí hợp lệ (số nguyên).")

        elif choice == '6':
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại (1-6).")


if __name__ == "__main__":
    main()