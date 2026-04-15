import pandas as pd
import numpy as np

# Đọc dữ liệu
df = pd.read_csv("student_performance_clean_step2.csv")

# Xử lý giá trị thiếu
df["gender"] = df["gender"].fillna("Không rõ")
df["attendance_rate"] = df["attendance_rate"].fillna(
    df["attendance_rate"].median()
)
df["phone"] = df["phone"].fillna("Chưa cập nhật")

print("=== Sau khi xử lý dữ liệu thiếu ===")
print(df.isna().sum())

# Lưu kết quả
df.to_csv("student_performance_clean_step3.csv",
          index=False, encoding="utf-8-sig")