so_chi_nhanh = int(input("Nhập số lượng chi nhánh: "))

for cn in range(1, so_chi_nhanh + 1):
    print(f"\nChi nhánh {cn}:")

    for lop in range(1, 3):
        while True:
            hoc_vien = int(input(f"  Nhập số học viên đi học của lớp {lop}: "))

            if hoc_vien < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                continue

            if hoc_vien == 0:
                print(f"Chi nhánh {cn} - Lớp {lop}: Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
                break

            if hoc_vien >= 20:
                print(f"Chi nhánh {cn} - Lớp {lop}: Lớp học ổn định")
            else:
                print(f"Chi nhánh {cn} - Lớp {lop}: Lớp cần được nhắc nhở theo dõi")
            break
