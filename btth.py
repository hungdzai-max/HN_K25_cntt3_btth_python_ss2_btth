print("=========================================================")
print("    HỆ THỐNG ĐÁNH GIÁ & PHÂN LUỒNG BỆNH NHÂN TỔNG HỢP     ")
print("=========================================================")

# YÊU CẦU 1: NHẬP THÔNG TIN BỆNH NHÂN
# Thu thập dữ liệu thô từ bàn phím. Sử dụng .strip() để loại bỏ các khoảng trắng 
# thừa ở hai đầu chuỗi do người dùng vô tình gõ phải.
patient_name = input("Nhập tên bệnh nhân: ").strip()
birth_year = int(input("Nhập năm sinh (Ví dụ: 1995): "))
sick_days = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
base_fee = float(input("Nhập chi phí khám gốc (VNĐ): "))

CURRENT_YEAR = 2026 

# YÊU CẦU 2: KIỂM TRA DỮ LIỆU HỢP LỆ (GUARD CLAUSES)
# PHÂN TÍCH LOGIC: 
# - Sử dụng toán tử logic 'or' (Hoặc) để gộp các điều kiện lỗi. Chỉ cần một trong 
#   các dữ liệu đầu vào vi phạm quy chuẩn sinh học hoặc tài chính, toàn bộ biểu thức 
#   sẽ trả về True và kích hoạt nhánh chặn lỗi.
# - Tên trống: patient_name == ""
# - Năm sinh lỗi: Nhỏ hơn 1900 hoặc lớn hơn năm hiện tại (2026).
# - Số ngày bệnh lỗi: Không thể là số âm (< 0).
# - Nhiệt độ lỗi: Nằm ngoài giới hạn sinh học của con người (30°C đến 45°C).
# - Chi phí khám lỗi: Không thể miễn phí hoặc âm (<= 0).
if (patient_name == "" or 
    birth_year < 1900 or birth_year > CURRENT_YEAR or 
    sick_days < 0 or 
    temperature < 30 or temperature > 45 or 
    base_fee <= 0):
    
    print("\n[LỖI]: Dữ liệu nhập vào vi phạm quy chuẩn hệ thống!")
    print("Chương trình tự động kết thúc để bảo vệ tính toàn vẹn dữ liệu.")
    exit() 

# YÊU CẦU 3: TÍNH TOÁN THÔNG TIN
# PHÂN TÍCH LOGIC:
# - Tuổi tính bằng cách lấy năm hiện tại trừ đi năm sinh.
# - Sử dụng toán tử số học nhân (*) để tính 10% phụ phí hệ thống.
age = CURRENT_YEAR - birth_year
extra_fee = base_fee * 0.10
total_fee = base_fee + extra_fee

# YÊU CẦU 4: PHÂN LOẠI TÌNH TRẠNG SỨC KHỎE
# PHÂN TÍCH LOGIC:
# - Cấu trúc điều kiện đa nhánh 'if-elif-else' chạy tuần tự từ trên xuống dưới.
# - Do đó, điều kiện nào "hẹp nhất" và mang tính chất "nghiêm trọng nhất" phải được 
#   đưa lên đầu tiên (Sốt cao VÀ bệnh nhiều ngày). Nếu đặt điều kiện kiểm tra 
#   temperature > 37.5 lên trước, các ca bệnh nguy hiểm sẽ bị nuốt chửng ngay lập tức.
if temperature > 38 and sick_days > 3:
    health_status = "Nguy hiểm"
elif temperature > 38:
    health_status = "Sốt cao"
elif temperature > 37.5:
    health_status = "Sốt nhẹ"
else:
    health_status = "Bình thường"

# YÊU CẦU 5: ĐÁNH GIÁ MỨC ĐỘ ƯU TIÊN KHÁM (NESTED IF)
# PHÂN TÍCH LOGIC:
# - Đây là cấu trúc điều kiện lồng nhau. Phân luồng sâu hơn dựa trên kết quả của 
#   bước phân loại sức khỏe trước đó.
# - Hệ thống chỉ xem xét độ tuổi (> 60) để phân vào nhóm "Cấp cứu" khi và chỉ khi 
#   bệnh nhân đã được gắn nhãn "Nguy hiểm" ở nhánh ngoài.
if health_status == "Nguy hiểm":
    if age > 60:
        priority_level = "Cấp cứu"
    else:
        priority_level = "Ưu tiên cao"
else:
    priority_level = "Bình thường"

# YÊU CẦU 6: ĐÁNH GIÁ MỨC CHI PHÍ (TOÁN TỬ BA NGÔI - TERNARY OPERATOR)
# PHÂN TÍCH LOGIC:
# - Toán tử ba ngôi là cách viết rút gọn của cấu trúc if-else thông thường, giúp 
#   gán giá trị cho một biến trên một dòng lệnh đơn: <Giá trị nếu Đúng> if <Điều kiện> else <Giá trị nếu Sai>
# - Giúp tối ưu hóa tốc độ xử lý và làm mã nguồn phẳng (Flat code), dễ đọc hơn.
fee_level = "Cao" if total_fee > 500000 else "Thấp"


# YÊU CẦU 7: HIỂN THỊ KẾT QUẢ ĐẦU RA MONG MUỐN
print("\n" + "="*50)
print("=============== KẾT QUẢ SÀNG LỌC BỆNH NHÂN ===============")
print("="*50)
print(f" Họ và tên bệnh nhân : {patient_name.upper()}")
print(f" Tuổi thực tế        : {age} tuổi (Năm sinh: {birth_year})")
print(f" Tình trạng sức khỏe : {health_status} ({temperature}°C - Bệnh {sick_days} ngày)")
print(f" Mức độ ưu tiên khám : {priority_level.upper()}")
print("-" * 50)
print(f" Chi phí khám gốc    : {base_fee:,} VNĐ")
print(f" Phụ phí hệ thống (10%): {extra_fee:,} VNĐ")
print(f" Tổng chi phí thanh toán: {total_fee:,} VNĐ")
print(f" Phân khúc hóa đơn   : Mức {fee_level}")
print("=========================================================")