raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

# Input:
# - raw_data: chuỗi chứa dữ liệu nhiều nhân viên
# - choice: lựa chọn menu từ người dùng
# - search_id: mã nhân viên cần tìm

# Output:
# - hiển thị dữ liệu gốc
# - báo cáo nhân sự đã chuẩn hóa
# - kết quả tìm kiếm nhân viên

# Giải pháp:
# - dùng split("|") để tách từng nhân viên
# - dùng split(";") để tách từng trường dữ liệu
# - dùng strip() để xóa khoảng trắng
# - dùng upper() để chuẩn hóa ID và phòng ban
# - dùng title() để chuẩn hóa họ tên
# - dùng replace("-", "") để xóa dấu -
# - dùng isdigit() để kiểm tra số điện thoại hợp lệ
# - dùng while True để tạo menu lặp

# Thuật toán:
# 1. Hiển thị menu
# 2. Người dùng nhập lựa chọn
# 3. Nếu chọn 1 -> hiển thị dữ liệu gốc
# 4. Nếu chọn 2 -> chuẩn hóa và in báo cáo
# 5. Nếu chọn 3 -> tìm kiếm nhân viên theo ID
# 6. Nếu chọn 4 -> thoát chương trình
# 7. Nếu nhập sai -> báo lỗi và hiển thị lại menu

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    if choice == "1":

        print("\n===== DỮ LIỆU GỐC =====")
        print(raw_data)

    elif choice == "2":

        employees = raw_data.split("|")

        print("\n===== BÁO CÁO NHÂN SỰ =====")

        print(f"{'ID':<12}{'HỌ TÊN':<25}{'SỐ ĐIỆN THOẠI':<20}{'PHÒNG BAN'}")

        for employee in employees:

            parts = employee.split(";")

            employee_id = parts[0].strip().upper()

            full_name = parts[1].strip().title()

            phone = parts[2].strip()

            department = parts[3].strip().upper()

            phone = phone.replace("-", "")

            if phone.isdigit():

                hidden_phone = "******" + phone[-4:]

            else:

                hidden_phone = "Invalid Format"

            print(f"{employee_id:<12}{full_name:<25}{hidden_phone:<20}{department}")

    elif choice == "3":

        search_id = input("Nhập mã nhân viên cần tìm: ")

        search_id = search_id.strip().upper()

        employees = raw_data.split("|")

        found = False

        for employee in employees:

            parts = employee.split(";")

            employee_id = parts[0].strip().upper()

            full_name = parts[1].strip().title()

            phone = parts[2].strip()

            department = parts[3].strip().upper()

            phone = phone.replace("-", "")

            if phone.isdigit():

                hidden_phone = "******" + phone[-4:]

            else:

                hidden_phone = "Invalid Format"

            if search_id == employee_id:

                print("\n===== THÔNG TIN NHÂN VIÊN =====")

                print(f"ID: {employee_id}")
                print(f"Họ tên: {full_name}")
                print(f"Số điện thoại: {hidden_phone}")
                print(f"Phòng ban: {department}")

                found = True

                break

        if found == False:

            print("Không tìm thấy nhân viên")

    elif choice == "4":

        print("Thoát chương trình")

        break

    else:

        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")