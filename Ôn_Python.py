grades_list = [8.5, 6.5, 4.0, 9.0, 7.2]

def input_grades(arr):
    while True:
        user_input = input("Nhập điểm học sinh (Từ 0 đến 10, hoặc nhập -1 để dừng): ").strip()
        try:
            score = float(user_input)
        except ValueError:
            print("Định dạng không hợp lệ! Vui lòng nhập số!")
            continue

        if score == -1:
            break

        if score < 0 or score > 10:
            print("Điểm không hợp lệ! Vui lòng nhập trong khoảng từ 0 đến 10!")
            continue

        arr.append(score)

def show_grades(arr):
    if len(arr) == 0:
        print("Danh sách điểm hiện đang trống!")
        return
    print("\n--- DANH SÁCH ĐIỂM HỌC SINH ---")
    student_index = 1
    for score in arr:
        print(f"Học sinh {student_index}: {score} điểm")
        student_index += 1

def show_statistics(arr):
    if len(arr) == 0:
        print("Chưa có dữ liệu để thực hiện thống kê!")
        return
    
    total_score = sum(arr)
    average = total_score / len(arr)
    
    passed_count = 0
    for score in arr:
        if score >= 5:
            passed_count += 1
            
    if average >= 8:
        rank = "Giỏi"
    elif average >= 6.5:
        rank = "Khá"
    elif average >= 5:
        rank = "Trung bình"
    else:
        rank = "Yếu"
        
    highest = max(arr)
    lowest = min(arr)
    
    print("\n--- BÁO CÁO THỐNG KÊ LỚP HỌC ---")
    print(f"Tổng số học sinh     : {len(arr)}")
    print(f"Điểm trung bình lớp  : {average:.2f}")
    print(f"Điểm cao nhất        : {highest}")
    print(f"Điểm thấp nhất       : {lowest}")
    print(f"Số học sinh đạt (>=5): {passed_count}")
    print(f"Xếp loại lớp học     : {rank}")

def main():
    while True:
        choice = input("""
========== HỆ THỐNG QUẢN LÝ ĐIỂM ==========
1. Nhập điểm học sinh
2. Hiển thị danh sách điểm
3. Xem báo cáo thống kê và xếp loại lớp
4. Thoát chương trình
===========================================
Chọn chức năng (1-4): """).strip()
        
        match choice:
            case "1":
                input_grades(grades_list)
            case "2":
                show_grades(grades_list)
            case "3":
                show_statistics(grades_list)
            case "4":
                print("\nCảm ơn bạn đã sử dụng phần mềm!")
                break
            case _:
                print("Lựa chọn sai! Vui lòng nhập đúng số từ 1 đến 4!")

if __name__ == "__main__":
    main()