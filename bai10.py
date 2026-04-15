import pandas as pd

# Đọc dữ liệu hoàn chỉnh
df = pd.read_csv("student_performance_clean_step8.csv", encoding="utf-8-sig")

# Lưu file dữ liệu sạch
df.to_csv(
    "student_performance_clean.csv",
    index=False,
    encoding="utf-8-sig"
)

print("✅ Đã lưu file student_performance_clean.csv")