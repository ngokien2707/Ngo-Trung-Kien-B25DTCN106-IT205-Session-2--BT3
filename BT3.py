# Họ và tên (string)
# tuổi (int)
# sử dụng if - elif- else ( lồng if-else)



full_name = input("Nhập tên bệnh nhân: ")
age = int(input("Nhập tuổi bệnh nhân: "))

if full_name == "" or full_name == " ":
    print("Lỗi: Tên không hợp lệ")
elif age < 0 or age > 150:
    print("Lỗi: Tuổi không hợp lệ")
else:
    if age < 6:
        priority = "Ưu tiên rất cao"
    elif age <= 17:
        priority = "Ưu tiên cao"
    elif age <= 60:
        priority = "Khám thường"
    else:
        priority = "Ưu tiên cao"

    print("Tên bệnh nhân:", full_name)
    print("Tuổi:", age)
    print("Mức ưu tiên:", priority)