import re
from datetime import datetime

mau = re.compile(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (OK|FAILED) user=(\w+) ip=([\d.]+)")

def phan_tich_dong(dong):
    m = mau.search(dong)
    if not m:
        return None

    thoi_gian, trang_thai, user, ip = m.groups()
    thoi_gian = datetime.strptime(thoi_gian, "%Y-%m-%d %H:%M:%S")        # đổi chuỗi thành datetime bằng strptime

    return {
        "time": thoi_gian,
        "status": trang_thai,
        "user": user,
        "ip": ip,
    }

def doc_file(ten_file):
    danh_sach = []
    bo_qua = 0
    with open(ten_file, "r", encoding="utf-8") as f:
        for dong in f:
            ban_ghi = phan_tich_dong(dong.strip())
            if ban_ghi is None:
                bo_qua=bo_qua+1          # tăng biến bo_qua lên 1
            else:
                danh_sach.append(ban_ghi)         # thêm ban_ghi vào danh_sach (gợi ý: .append)
    return danh_sach, bo_qua

danh_sach, bo_qua = doc_file("sample_log_v2.txt")
print("Số dòng hợp lệ:", len(danh_sach))
print("Số dòng bị bỏ qua:", bo_qua)
print(danh_sach[0])
print(danh_sach[0]["time"], danh_sach[-1]["time"])