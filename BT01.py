# Giải thích khái niệm “luồng thực thi từ trên xuống dưới” của cấu trúc if-elif-else.
# Chỉ ra nguyên nhân tại sao khối lệnh RED bị bỏ qua.

# Trả lời: Bởi vì luồng thực thi từ trên xuống dưới của cấu trúc if-elif-else bị sai thứ tự khiến cho 
# lệnh sẽ in ra YELLOW liên tục miễn là nhịp tim lớn hơn 100 vì thế khi nhịp tim 135 nhịp/phút thuộc mức ĐỎ(RED) cũng sẽ 
# in ra YELLOW


print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

if heart_rate > 120: 
    print("Priority: RED - Critical Condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else: 
    print("Priority: GREEN - Stable. Please wait in lobby.")

print("Triage process completed.")