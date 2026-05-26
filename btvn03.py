print("===== HỆ THỐNG KIOSK NHẬP LIỆU NHÂN SỰ =====")

# Vòng lặp xử lý 3 nhân viên
for employee_number in range(1, 4):

    print("--- Nhập thông tin nhân viên số", employee_number, "---")

    # Nhập dữ liệu
    employee_id = input("Nhập mã nhân viên: ")
    full_name = input("Nhập họ và tên: ")
    department = input("Nhập phòng ban: ")

    # Kiểm tra dữ liệu rỗng hoặc chỉ chứa khoảng trắng
    if employee_id.strip() == "" or full_name.strip() == "":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue

    # In phiếu hồ sơ điện tử
    print("========== PHIẾU HỒ SƠ NHÂN SỰ ==========")
    print("Mã nhân viên :", employee_id)
    print("Họ và tên    :", full_name)
    print("Phòng ban    :", department)
    print("=========================================")

print("\nĐã hoàn tất onboarding cho 3 nhân viên!")