while True:
    department_count = int(input("Nhập số lượng chi nhánh : "))
    if department_count >= 0:
        break 
    else:
        print("Số lượng chi nhánh phải lớn hơn 0 . Nhập lại")
    

for department in range(1 , department_count + 1):
    print(f"\n Chi nhánh {department} :")

    for place in range(1,3):
        while True:
            students_count = int(input(f"Nhập số học viên đi học của lớp {place} :  "))
            if students_count < 0:
                print("Số học viên không hợp lệ")
                continue
            elif students_count == 0:
                print("Lớp vắng . bỏ qua lớp này")
                break
            elif students_count < 20:
                print(f"Chi nhánh {department} - Lớp {place}")
                print("Lớp cần được nhắc nhở")
                break
            else:
                print(f"Chi nhánh {department} - Lớp {place} ")
                print("Lớp ổn định")
