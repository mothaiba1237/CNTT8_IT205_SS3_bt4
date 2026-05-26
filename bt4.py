# 1. PHÂN TÍCH & ĐỀ XUẤT GIẢI PHÁP

# INPUT:
# - Số lượng nhân sự mới (kiểu int)

# OUTPUT:
# - Báo lỗi nếu số <= 0
# - Hoặc thông báo thành công nếu số > 0

# GIẢI PHÁP 1:
# - Dùng while True + break

# GIẢI PHÁP 2:
# - Dùng while với điều kiện number <= 0

# SO SÁNH:
# - while True: ngắn gọn hơn
# - while condition: dễ hiểu hơn

# LỰA CHỌN:
# - Chọn while condition vì rõ ràng và dễ đọc.

# 2. TRIỂN KHAI CODE

print("=== HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ===")

employee_count = 0

while employee_count <= 0:
    employee_count = int(
        input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
    )
    if employee_count <= 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.\n")

print(f"\n[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {employee_count} nhân sự mới!")

print("=== CHƯƠNG TRÌNH KẾT THÚC ===")