import pandas as pd
import re

# Đọc dữ liệu
df = pd.read_csv("student_performance_step2.csv", encoding="utf-8-sig")

print("=== Dữ liệu ban đầu ===")
print(df.head())


# Hàm tách họ tên
def split_name(full_name):
    if pd.isna(full_name):
        return pd.Series([None, None, None])

    parts = re.split(r"\s+", full_name.strip())

    if len(parts) == 1:
        return pd.Series([parts[0], "", ""])
    elif len(parts) == 2:
        return pd.Series([parts[0], "", parts[1]])
    else:
        return pd.Series([parts[0], " ".join(parts[1:-1]), parts[-1]])


# Áp dụng hàm
df[["last_name", "middle_name", "first_name"]] = df["full_name"].apply(split_name)

print("\n=== Sau khi tách họ tên ===")
print(df[["full_name", "last_name", "middle_name", "first_name"]].head())

# Lưu kết quả
df.to_csv("student_performance_step3.csv", index=False, encoding="utf-8-sig")
print("\n✅ Đã lưu file: student_performance_step3.csv")