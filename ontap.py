import csv
import pandas as pd
import matplotlib.pyplot as plt


FILE = "data.csv"



#  TÍNH ĐIỂM, XẾP LOẠI

def tinh_diem_tb(toan, ly, hoa):
    return round((toan + ly + hoa) / 3, 2)


def xep_loai(diem_tb):
    if diem_tb >= 8:
        return "Giỏi"
    elif diem_tb >= 6.5:
        return "Khá"
    elif diem_tb >= 5:
        return "Trung Bình"
    else:
        return "Yếu"


# GHI / ĐỌC FILE CSV

def load_data():
    ds = []
    try:
        with open(FILE, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                row["diem_toan"] = float(row["diem_toan"])
                row["diem_ly"] = float(row["diem_ly"])
                row["diem_hoa"] = float(row["diem_hoa"])
                row["diem_tb"] = float(row["diem_tb"])
                ds.append(row)
    except FileNotFoundError:
        pass

    return ds


def save_data(ds):
    with open(FILE, mode='w', encoding='utf-8', newline='') as f:
        fieldnames = ["id", "ten", "diem_toan", "diem_ly", "diem_hoa", "diem_tb", "xep_loai"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(ds)


#  1: HIỂN THỊ DS SV

def show(ds):
    print("\n===== DANH SÁCH SINH VIÊN =====")
    if len(ds) == 0:
        print("Danh sách trống!")
        return

    print(f"{'ID':<10}{'Tên':<20}{'Toán':<10}{'Lý':<10}{'Hóa':<10}{'TB':<10}{'Xếp loại'}")
    print("-" * 70)
    for sv in ds:
        print(f"{sv['id']:<10}{sv['ten']:<20}{sv['diem_toan']:<10}{sv['diem_ly']:<10}"
              f"{sv['diem_hoa']:<10}{sv['diem_tb']:<10}{sv['xep_loai']}")



#  2: THÊM SV

def add(ds):
    print("\n===== THÊM SINH VIÊN =====")

    id_sv = input("Nhập mã SV: ").upper()

    # Kiểm tra trùng mã
    for sv in ds:
        if sv["id"] == id_sv:
            print(" Mã sinh viên đã tồn tại!")
            return

    ten = input("Nhập tên: ")

    # Nhập điểm
    try:
        toan = float(input("Điểm Toán: "))
        ly = float(input("Điểm Lý: "))
        hoa = float(input("Điểm Hóa: "))
        if not (0 <= toan <= 10 and 0 <= ly <= 10 and 0 <= hoa <= 10):
            print(" Điểm phải trong khoảng 0-10!")
            return
    except:
        print(" Điểm phải là số!")
        return

    diem_tb = tinh_diem_tb(toan, ly, hoa)
    loai = xep_loai(diem_tb)

    sv = {
        "id": id_sv,
        "ten": ten,
        "diem_toan": toan,
        "diem_ly": ly,
        "diem_hoa": hoa,
        "diem_tb": diem_tb,
        "xep_loai": loai
    }

    ds.append(sv)
    print(" Thêm sinh viên thành công!")



# 3: CẬP NHẬT SV

def update(ds):
    print("\n===== CẬP NHẬT SINH VIÊN =====")
    ma = input("Nhập mã SV cần sửa: ").upper()

    for sv in ds:
        if sv["id"] == ma:
            print("Tìm thấy sinh viên:", sv["ten"])

            try:
                toan = float(input("Điểm Toán mới: "))
                ly = float(input("Điểm Lý mới: "))
                hoa = float(input("Điểm Hóa mới: "))
            except:
                print("Điểm phải là số!")
                return

            sv["diem_toan"] = toan
            sv["diem_ly"] = ly
            sv["diem_hoa"] = hoa
            sv["diem_tb"] = tinh_diem_tb(toan, ly, hoa)
            sv["xep_loai"] = xep_loai(sv["diem_tb"])

            print("Cập nhật thành công!")
            return

    print("Không tìm thấy sinh viên!")



# 4: XOÁ SV

def delete(ds):
    print("\n===== XOÁ SINH VIÊN =====")
    ma = input("Nhập mã SV cần xoá: ").upper()

    for sv in ds:
        if sv["id"] == ma:
            xn = input("Bạn có chắc muốn xoá? (y/n): ").lower()
            if xn == "y":
                ds.remove(sv)
                print("Xoá thành công!")
            return

    print("Không tìm thấy sinh viên!")



# 5: TÌM KIẾM SV

def search(ds):
    print("\n===== TÌM KIẾM SINH VIÊN =====")
    key = input("Nhập tên hoặc mã SV: ").lower()

    rs = [sv for sv in ds if key in sv["ten"].lower() or key == sv["id"].lower()]

    if rs:
        show(rs)
    else:
        print("Không tìm thấy sinh viên nào!")



# 6: SẮP XẾP DS

def soft(ds):
    print("\n1. Sắp xếp theo điểm TB giảm dần")
    print("2. Sắp xếp theo tên A-Z")
    chon = input("Chọn: ")

    if chon == "1":
        ds.sort(key=lambda x: x["diem_tb"], reverse=True)
    elif chon == "2":
        ds.sort(key=lambda x: x["ten"])
    print("Sắp xếp thành công!")
    
    



# 7: THỐNG KÊ

def statistics(ds):
    print("\n===== THỐNG KÊ XẾP LOẠI =====")

    dem = {"Giỏi": 0, "Khá": 0, "Trung Bình": 0, "Yếu": 0}

    for sv in ds:
        dem[sv["xep_loai"]] += 1

    print(dem)
    return dem


#  8: VẼ BIỂU ĐỒ

def draw(ds):
    dem = statistics(ds)

    labels = list(dem.keys())
    values = list(dem.values())

    plt.figure(figsize=(6, 6))
    plt.pie(values, labels=labels, autopct="%1.1f%%")
    plt.title("Tỷ lệ xếp loại sinh viên")
    plt.show()



# MENU 

def menu():
    ds = load_data()

    while True:
        print("\n===== MENU =====")
        print("1. Hiển thị danh sách")
        print("2. Thêm sinh viên")
        print("3. Cập nhật sinh viên")
        print("4. Xoá sinh viên")
        print("5. Tìm kiếm sinh viên")
        print("6. Sắp xếp")
        print("7. Thống kê")
        print("8. Vẽ biểu đồ")
        print("9. Lưu file CSV")
        print("10. Thoát")

        chon = input("Chọn chức năng: ")

        if chon == "1":
            show(ds)
        elif chon == "2":
            add(ds)
        elif chon == "3":
            update(ds)
        elif chon == "4":
            delete(ds)
        elif chon == "5":
            search(ds)
        elif chon == "6":
            soft(ds)
            show(ds)
        elif chon == "7":
            statistics(ds)
        elif chon == "8":
            draw(ds)
        elif chon == "9":
            save_data(ds)
            print(" Đã lưu vào file CSV!")
        elif chon == "10":
            save_data(ds)
            print(" Thoát chương trình...")
            break
        else:
            print(" Lựa chọn không hợp lệ!")


menu()
