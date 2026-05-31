# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}
# Lấy mã nhân viên
employee_id = employee["employee_id"]  #employee_id = employee[0] gây lỗi vì dictionary không truy cập bằng index
# Lấy họ tên nhân viên
full_name = employee["full_name"]   #sai vì key đúng là "full_name"
# Cập nhật trạng thái nhân viên
employee["status"] = "official"  #employee["employee_status"] = "official" chưa cập nhật đúng vì key trạng thái là "status"
# Thêm lương cơ bản
employee["base_salary"] = 15000000 #employee.append("base_salary", 15000000) sai vì dictionary không có phương thức append()
# Xóa thông tin phòng ban
del employee["department"]  # del employee["team"] sai vì key cần xóa là "department", không phải "team"
# Hiển thị kết quả
print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)

