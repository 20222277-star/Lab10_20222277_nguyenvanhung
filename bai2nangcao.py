import pandas as pd

# Đọc dữ liệu từ bài 1 nâng cao
df = pd.read_csv("student_performance_step1.csv", encoding="utf-8-sig")

print("=== Dữ liệu ban đầu ===")
print(df.head())

# Chuyển đổi cột birth_date sang datetime
df["birth_date"] = pd.to_datetime(df["birth_date"], errors="coerce")

# Tính tuổi
current_year = pd.Timestamp.now().year
df["age"] = current_year - df["birth_date"].dt.year

# Kiểm tra các giá trị tuổi không hợp lý
invalid_age = df[(df["age"] < 15) | (df["age"] > 100)]

print("\n=== Các trường hợp tuổi không hợp lý ===")
print(invalid_age[["student_id", "birth_date", "age"]])

# Lưu kết quả
df.to_csv("student_performance_step2.csv", index=False, encoding="utf-8-sig")
print("\n✅ Đã lưu file: student_performance_step2.csv")