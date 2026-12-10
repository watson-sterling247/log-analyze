import sys
def doc_log(ten_file):
    dem = {}
    bo_qua = 0
    with open(ten_file, "r", encoding="utf-8") as f:
        for dong in f:
            if "FAILED" in dong:
                if "user=" in dong:
                    user = dong.strip().split("user=")[1]
                    dem[user] = dem.get(user, 0) + 1
                else:
                    bo_qua = bo_qua + 1
    return dem, bo_qua


def in_bao_cao(dem, nguong):
    if len(dem) == 0:
        print("Không có lần thất bại nào")
        return

    for user, so_lan in dem.items():
        print(user, "->", so_lan, "lần thất bại")
        if so_lan >= nguong:
            print("<-- Đáng ngờ -->")

    nhieu_nhat = max(dem.values())
    for user, so_lan in dem.items():
        if so_lan == nhieu_nhat:
            print("Nhiều nhất:", user, "(", so_lan, "lần )")

def dem_dong_chua (ten_file, tu_khoa):
    dong_chua=0
    with open(ten_file, "r", encoding="utf-8") as f:
        for dong in f:
            if tu_khoa in dong:
               dong_chua=dong_chua+1
    return dong_chua

def ti_le_that_bai(ten_file):
    # Chỉ tính các dòng có chứa "login"; dòng trống/lạ không được tính
    that_bai = dem_dong_chua(ten_file, "FAILED")
    tong = dem_dong_chua(ten_file, "login")
    if tong == 0:
        return 0
    return that_bai / tong * 100
# Phần chạy chính
if len(sys.argv) < 2:
    print("Cách dùng: python ''Learning with Claude.py'' <file_log>")
    sys.exit(1)

ten_file = sys.argv[1]

try:
    dem, bo_qua = doc_log(ten_file)
    try:
        nguong = int(input("Nhập ngưỡng: "))
        in_bao_cao(dem, nguong)
    except ValueError:
        print("Nhập số thôi!")
    tu_khoa = input("Nhập từ khóa muốn tìm: ")
    print(dem_dong_chua(ten_file, tu_khoa))
    if bo_qua > 0:
        print("Số dòng sai định dạng bị bỏ qua:", bo_qua)
    print("Tỉ lệ thất bại:", round(ti_le_that_bai(ten_file), 1), "%")
except FileNotFoundError:
    print("Không tìm thấy file: ", ten_file)


