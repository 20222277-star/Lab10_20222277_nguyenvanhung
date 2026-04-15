import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("student_performance_clean_step8.csv", encoding="utf-8-sig")

# Tính IQR
q1 = df["attendance_rate"].quantile(0.25)
q3 = df["attendance_rate"].quantile(0.75)
iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

# Lọc outlier
outlier_df = df[
    (df["attendance_rate"] < lower) |
    (df["attendance_rate"] > upper)
]

print("=== Các giá trị bất thường ===")
print(outlier_df[["student_id", "attendance_rate"]])

# Lưu danh sách nghi ngờ
outlier_df.to_csv(
    "attendance_outliers.csv",
    index=False,
    encoding="utf-8-sig"
)

# Lưu lại ngưỡng IQR để tham khảo
with open("iqr_summary.txt", "w", encoding="utf-8") as f:
    f.write(f"Q1: {q1}\nQ3: {q3}\nIQR: {iqr}\n")
    f.write(f"Lower Bound: {lower}\nUpper Bound: {upper}\n")