import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("student_performance_clean_step7.csv", encoding="utf-8-sig")

# Phân loại học lực
bins = [0, 5, 6.5, 8, 10]
labels = ["Yếu", "Trung bình", "Khá", "Giỏi"]

df["level"] = pd.cut(
    df["score_python"],
    bins=bins,
    labels=labels,
    include_lowest=True
)

print("=== Phân loại học lực ===")
print(df[["student_id", "score_python", "level"]].head())

# Lưu kết quả
df.to_csv("student_performance_clean_step8.csv",
          index=False, encoding="utf-8-sig")