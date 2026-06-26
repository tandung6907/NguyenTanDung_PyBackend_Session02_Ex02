# PHẦN 1: PHÂN TÍCH LỖI
# Mã nguồn lỗi ban đầu
#   from fastapi import FastAPI
#
#   app = FastAPI()
#
#   students = [
#       {"id": 1, "name": "An"},
#       {"id": 2, "name": "Binh"},
#       {"id": 3, "name": "Cuong"},
#   ]
#
#   @app.get("/student")
#   def get_student():
#       return students[0]
#
# Trả lời câu hỏi
# 1. Endpoint hiện tại trong source code là gì?
#    -> Endpoint hiện tại là GET /student (số ít, không có "s").
#       Đây là route được khai báo bằng decorator @app.get("/student")
#       ngay phía trên hàm xử lý get_student().
#
# 2. Vì sao khi gọi GET /students lại bị lỗi 404 Not Found?
#    -> Vì FastAPI chỉ định tuyến (route) chính xác theo đường dẫn đã khai
#       báo trong decorator. Source code chỉ khai báo route "/student",
#       không có route "/students". Do đó khi tester gọi GET /students,
#       FastAPI không tìm thấy route nào khớp -> trả về lỗi 404 Not Found.
#
# 3. Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách
#    sinh viên?
#    -> Theo quy ước REST API, danh từ số nhiều (students) thường được
#       dùng cho endpoint trả về một danh sách (collection) nhiều bản ghi,
#       còn danh từ số ít (student) thường dùng cho endpoint trả về MỘT
#       bản ghi cụ thể (ví dụ /student/{id}). Ở đây yêu cầu nghiệp vụ là
#       lấy TOÀN BỘ danh sách sinh viên, nên tên "/student" gây hiểu nhầm
#       về ý nghĩa nghiệp vụ và không khớp với yêu cầu khách hàng.
#
# 4. Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?
#    -> students[0] chỉ lấy ra phần tử đầu tiên trong danh sách (một sinh
#       viên duy nhất), trong khi yêu cầu nghiệp vụ là API phải trả về
#       TOÀN BỘ danh sách sinh viên để frontend hiển thị lên màn hình
#       quản lý. Vì vậy phải trả về toàn bộ biến students, không phải
#       chỉ một phần tử của nó.
#
# 5. API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?
#    -> GET /students (danh từ số nhiều, đúng với việc trả về danh sách).
#
# PHẦN 2: SỬA LỖI
# - Endpoint đúng: GET /students
# - Trả về toàn bộ danh sách sinh viên (return students)
# - Đổi tên hàm thành get_students() cho rõ nghĩa, đúng với việc lấy
#   danh sách (số nhiều), tránh nhầm với hàm lấy 1 sinh viên.

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]


@app.get("/students")
def get_students():
    """
    Endpoint lấy toàn bộ danh sách sinh viên.
    Đáp ứng đúng yêu cầu nghiệp vụ: trả về danh sách đầy đủ
    cho frontend hiển thị lên màn hình quản lý sinh viên.
    """
    return students
