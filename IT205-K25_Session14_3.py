# 1. PHÂN TÍCH INPUT/OUTPUT
# Input:
# - Lựa chọn menu: Chuỗi (str) từ "1" đến "5"
# - Mã học viên: Chuỗi (str), xóa khoảng trắng và viết hoa (.strip().upper())
# - Tên học viên: Chuỗi (str), chuẩn hóa chữ cái đầu (.title())
# - Điểm Toán/Anh: Chuỗi (str), kiểm tra ký tự số rồi chuyển thành số thực (float)

# Output:
# - Danh sách thông tin học viên ra màn hình
# - Kết quả kiểm tra điểm hợp lệ và học viên tìm thấy
# - Điểm trung bình và kết quả xếp loại học lực tương ứng
# - Các thông báo thành công hoặc thông báo lỗi dữ liệu đầu vào


# 2. ĐỀ XUẤT GIẢI PHÁP
# - Gom toàn bộ luồng điều khiển và vòng lặp hiển thị menu vào trong hàm def main()
# - Lưu dữ liệu bằng List chứa Dictionary để dễ dàng quản lý thông tin học viên
# - Tách các chức năng thành các hàm def ngắn gọn để code sạch và dễ bảo trì
# - Kiểm tra điểm số bằng cách loại bỏ dấu chấm '.' rồi dùng .isdigit() (không dùng try)
# - Duyệt vòng lặp for để tìm học viên theo mã số
# - Dùng cấu trúc if-elif để phân chia các mức học lực
# - Chuẩn hóa dữ liệu văn bản bằng .strip(), .upper() và .title()


# 3. THIẾT KẾ THUẬT TOÁN
# Bước 1: Tạo danh sách học viên ban đầu students có sẵn dữ liệu
# Bước 2: Định nghĩa hàm main() chứa vòng lặp while True hiển thị danh mục lựa chọn
# Bước 3: Kiểm tra lựa chọn nhập vào bên trong hàm main() để gọi hàm tương ứng:
# - Lựa chọn 1: Gọi hàm display_students() để in danh sách học viên
# - Lựa chọn 2: Gọi hàm add_student() để nhập, kiểm tra và thêm học viên mới
# - Lựa chọn 3: Gọi hàm update_score() để tìm học viên và nhập điểm mới
# - Lựa chọn 4: Gọi hàm evaluate_students() để tính điểm trung bình và xếp loại
# - Lựa chọn 5: In câu chào và thoát chương trình bằng lệnh break
# - Nhập ký tự khác: Báo lỗi và quay lại vòng lặp menu
# Bước 4: Gọi hàm main() ở cuối file để kích hoạt chương trình

students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]


def validate_score(score_str):
    clean_str = score_str.replace('.', '', 1)
    if clean_str.isdigit():
        score = float(score_str)
        if 0 <= score <= 10:
            return True
    return False

def find_student_by_id(student_list, student_id):
    clean_id = student_id.strip().upper()
    for student in student_list:
        if student["student_id"] == clean_id:
            return student
    return None


def display_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    
    for idx, st in enumerate(student_list, 1):
        print(f"{idx}. Mã: {st['student_id']} | Tên: {st['name']} | Toán: {st['math_score']} | Anh: {st['english_score']}")

def add_student(student_list):
    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()
        if not student_id:
            print("Mã học viên không được để trống!")
            continue
        
        if find_student_by_id(student_list, student_id):
            print("Mã học viên đã tồn tại!")
            continue
        break
            
    while True:
        name = input("Nhập tên học viên: ").strip().title()
        if not name:
            print("Tên học viên không được để trống!")
            continue

        break

    while True:
        math_str = input("Nhập điểm Toán: ").strip()
        if validate_score(math_str):
            math_score = float(math_str)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    while True:
        english_str = input("Nhập điểm Anh: ").strip()
        if validate_score(english_str):
            english_score = float(english_str)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    student_list.append({
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    })
    print("Thêm học viên thành công!")

def update_score(student_list):
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    student = find_student_by_id(student_list, student_id)
    
    if not student:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return

    while True:
        new_math_score = input("Nhập điểm Toán mới: ").strip()
        if validate_score(new_math_score):
            student["math_score"] = float(new_math_score)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")

    while True:
        new_english_score = input("Nhập điểm Anh mới: ").strip()
        if validate_score(new_english_score):
            student["english_score"] = float(new_english_score)
            break
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")
        
    print("Cập nhật điểm thi thành công!")
    
    
def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    if average_score >= 6.5:
        return "Khá"
    if average_score >= 5.0:
        return "Trung bình"
    return "Yếu"


def evaluate_students(student_list):
    if not student_list:
        print("Chưa có dữ liệu học viên.")
        return
    for st in student_list:
        avg_score = (st["math_score"] + st["english_score"]) / 2
        rank = get_rank(avg_score)
        print(f"Mã: {st['student_id']} | Tên: {st['name']} | ĐTB: {avg_score} | Xếp loại: {rank}")



def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
        print("1. Hiển thị danh sách học viên")
        print("2. Thêm học viên mới")
        print("3. Cập nhật điểm thi theo mã học viên")
        print("4. Đánh giá học lực của toàn bộ học viên")
        print("5. Thoát chương trình")
        
        choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
        
        if choice == "1":
            display_students(students)
        elif choice == "2":
            add_student(students)
        elif choice == "3":
            update_score(students)
        elif choice == "4":
            evaluate_students(students)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

main()