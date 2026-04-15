import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("student_performance_step3.csv", encoding="utf-8-sig")

# Tạo bảng thống kê mô tả
summary = df.describe(include="all")

# Lưu file CSV
df.to_csv(
    "student_performance_advanced_clean.csv",
    index=False,
    encoding="utf-8-sig"
)

# Lưu file Excel với nhiều sheet
with pd.ExcelWriter(
        "student_performance_advanced_clean.xlsx",
        engine="openpyxl"
) as writer:
    df.to_excel(writer, sheet_name="Cleaned Data", index=False)
    summary.to_excel(writer, sheet_name="Summary Statistics")

print("✅ Đã lưu file CSV và Excel thành công!")