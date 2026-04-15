import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("student_performance_clean_step6.csv", encoding="utf-8-sig")

# Chuyển đổi sang datetime
df["birth_date"] = pd.to_datetime(
    df["birth_date"],
    errors="coerce",
    dayfirst=True
)

print("=== Số giá trị ngày sinh không hợp lệ ===")
print(df["birth_date"].isna().sum())

print("\n=== Kiểu dữ liệu sau chuyển đổi ===")
print(df.info())

# Lưu kết quả
df.to_csv("student_performance_clean_step7.csv",
          index=False, encoding="utf-8-sig")