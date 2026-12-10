import random
from datetime import datetime, timedelta

users = ["admin", "root", "watson", "ame"]
ips = ["192.168.1.105", "10.0.0.47", "172.16.5.203", "203.0.113.42", "198.51.100.76"]
thoi_gian = datetime(2026, 12, 10, 8, 0, 0)  # thời điểm bắt đầu
with open("sample_log_v2.txt", "w", encoding="utf-8") as f:
    for i in range(300):
        thoi_gian = thoi_gian + timedelta(seconds=random.randint(1, 30))
        status = random.choice(["FAILED", "OK"])
        user = random.choice(users)
        ip = random.choice(ips)
        dong = f"{thoi_gian.strftime('%Y-%m-%d %H:%M:%S')} {status} user={user} ip={ip}"
        f.write(dong + "\n")

(Get-Content sample_log_v2.txt).Count
(Select-String "203.0.113.42" sample_log_v2.txt).Count
(Select-String "FAILED user=\w+ ip=203.0.113.42" sample_log_v2.txt).Count