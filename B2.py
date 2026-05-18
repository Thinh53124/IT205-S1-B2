print("=== HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ===")

name_patient = input("Nhập tên bệnh nhân : ")

weight = float(input("Nhập cân nặng bệnh nhân : "))

print("\n=== KIỂM TRA DỮ LIỆU LƯU TRỮ ===")
print("Bệnh nhân : ", name_patient)
print("Cân nặng đã nhập : ", weight)

print("CẢNH BÁO - Kiểu dữ liệu đang lưu là : ", type(weight))

"""
Phân tích lỗi:

- Nguyên nhân:
+ Hàm input() trong Python luôn trả về dữ liệu kiểu chuỗi (str)
+ Biến weight nhận trực tiếp dữ liệu từ input() nhưng không ép kiểu sang float
+ Hệ thống chỉ hiển thị giá trị nhập vào mà không kiểm tra kiểu dữ liệu trước khi xử lý

=> Dữ liệu cân nặng bị lưu dưới dạng chuỗi (str) thay vì số thực (float)
"""