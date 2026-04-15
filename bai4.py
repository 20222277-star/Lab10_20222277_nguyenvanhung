import pandas as pd

# Đọc dữ liệu
df = pd.read_csv("student_performance_clean_step3.csv")

# Kiểm tra trùng lặp
print("Số dòng trùng hoàn toàn:", df.duplicated().sum())
print("Số dòng trùng theo student_id:",
      df.duplicated(subset=["student_id"]).sum())

# Xóa dữ liệu trùng
df = df.drop_duplicates()
df = df.drop_duplicates(subset=["student_id"], keep="first")

print("\n=== Dữ liệu sau khi loại bỏ trùng ===")
print(df)

# Lưu kết quả
df.to_csv("student_performance_clean_step4.csv",
          index=False, encoding="utf-8-sig")