employee_list = [
    {'id': 101, 'name': 'Nguyen Van A', 'salary': 10.0},
    {'id': 102, 'name': 'Le Thi B', 'salary': 15.5}
]

next_id = 103

while True:
    print("==========================================================")
    print("   QUẢN LÝ NHÂN SỰ - STAFF MANAGER")
    print("==========================================================")
    print("1. Thêm nhân viên mới")
    print("2. Danh sách nhân viên")
    print("3. Xóa nhân viên khỏi hệ thống")
    print("4. Thoát chương trình")
    print("==========================================================")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if choice == "1":
        print("\n--- THÊM NHÂN VIÊN MỚI ---")
        
        
        while True:
            employee_name = input("Nhập tên nhân viên: ").strip()
            if employee_name == "":
                print("Lỗi: Tên nhân viên không được để trống! Vui lòng nhập lại.")
            else:
                break
                
        while True:
            salary_input = input("Nhập mức lương (> 0): ").strip()
            
            is_duplicate = False
            if salary_input.count('.') <= 1 and salary_input.replace('.', '', 1).isdigit():
                is_duplicate = True
                
            if is_duplicate:
                employee_salary = float(salary_input)
                if employee_salary > 0:
                    break  
                else:
                    print("Lỗi: Mức lương phải là số dương (> 0)! Vui lòng nhập lại.")
            else:
                print("Lỗi: Định dạng lương không hợp lệ (phải là số)! Vui lòng nhập lại.")
        new_employee = {
            'id': next_id,
            'name': employee_name,
            'salary': employee_salary 
        }
        employee_list.append(new_employee)
        
        print(f"-> Thêm nhân viên thành công! ID: {next_id}\n")
        
        next_id += 1
        
    elif choice == "2":
        print("\n--- DANH SÁCH NHÂN VIÊN ---")
        
        if len(employee_list) == 0:
            print("Chưa có dữ liệu nhân sự!\n")
        else:
            print(f"{'ID':<12} | {'TÊN NHÂN VIÊN':<20} | {'MỨC LƯƠNG':<10}")
            print("-" * 52)
            
            for employee in employee_list:
                print(f"{employee['id']:<12} | {employee['name'].title():<20} | {employee['salary']:<10.1f}")
            print() 

    elif choice == "3":
        print("\n--- XÓA NHÂN VIÊN KHỎI HỆ THỐNG ---")
        del_id_input = input("Nhập ID nhân viên cần xóa: ").strip()
        
        if del_id_input == "": 
            print("Người dùng không được để trống!!")
        else: 
            if del_id_input.isdigit():
                del_id = int(del_id_input)
                
                found_index = -1
        
                for i in range(len(employee_list)):
                    if employee_list[i]['id'] == del_id:
                        found_index = i
                        break 
        
                if found_index != -1:
                    employee_list.pop(found_index)
                    print(f"-> Đã xóa nhân viên ID [{del_id}] thành công!\n")
                else:
                    print("-> Không tìm thấy nhân viên để xóa!\n")
            else:
                print("Lỗi: ID nhân viên phải là một dãy số nguyên!\n")
            
    elif choice == "4":
        print("\nCảm ơn bạn đã sử dụng hệ thống Quản lý Nhân sự! Chương trình kết thúc.")
        break 
    
    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ mục 1 đến 4.\n")