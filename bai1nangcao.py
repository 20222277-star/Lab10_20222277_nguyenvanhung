import pandas as pd
import re

# Đọc dữ liệu đã làm sạch từ các bài trước
try:
    df = pd.read_csv("student_performance_clean.csv", encoding="utf-8-sig")
except FileNotFoundError:
    print("❌ Không tìm thấy file 'student_performance_clean.csv'.")
    print("Hãy kiểm tra lại đường dẫn hoặc chạy các bài trước.")
    exit()

print("=== Dữ liệu ban đầu ===")
print(df.head())


# -------------------------------
# Hàm chuẩn hóa giới tính
# -------------------------------
def clean_gender(gender):
    if pd.isna(gender):
        return "Không rõ"

    gender = str(gender).strip().lower()
    mapping = {
        "nam": "Nam",
        "male": "Nam",
        "m": "Nam",
        "nữ": "Nữ",
        "nu": "Nữ",
        "female": "Nữ",
        "f": "Nữ"
    }
    return mapping.get(gender, "Không rõ")


# -------------------------------
# Hàm chuẩn hóa số điện thoại
# -------------------------------
def clean_phone(phone):
    if pd.isna(phone):
        return "Chưa cập nhật"

    phone = re.sub(r"\D", "", str(phone))
    return phone if phone else "Chưa cập nhật"


# Áp dụng các hàm làm sạch
df["gender"] = df["gender"].apply(clean_gender)
df["phone"] = df["phone"].apply(clean_phone)

print("\n=== Sau khi chuẩn hóa ===")
print(df[["student_id", "gender", "phone"]].head())

# Lưu kết quả
df.to_csv("student_performance_step1.csv",
          index=False,
          encoding="utf-8-sig")

print("\n✅ Đã lưu file: student_performance_step1.csv")