import pandas as pd
import numpy as np

# Đọc dữ liệu
df = pd.read_csv("student_performance_clean_step4.csv")

# Phát hiện điểm không hợp lệ
invalid_score = ~df["score_python"].between(0, 10)

print("=== Điểm không hợp lệ ===")
print(df.loc[invalid_score, ["student_id", "score_python"]])

# Xử lý điểm lỗi
df.loc[invalid_score, "score_python"] = np.nan

# Điền bằng trung vị
df["score_python"] = df["score_python"].fillna(
    df["score_python"].median()
)

print("\n=== Điểm sau khi chuẩn hóa ===")
print(df[["student_id", "score_python"]])

# Lưu file cuối cùng
df.to_csv("student_performance_clean_final.csv",
          index=False, encoding="utf-8-sig")

print("\n✅ Đã tạo file student_performance_clean_final.csv")