import pandas as pd

# Đọc dữ liệu từ bước trước
df = pd.read_csv("student_performance_clean_step4.csv", encoding="utf-8-sig")

# Chuẩn hóa họ tên
df["full_name"] = (
    df["full_name"]
    .astype("string")
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
    .str.title()
)

# Kiểm tra email hợp lệ
email_mask = df["email"].str.contains(
    r"^[\w\.-]+@[\w\.-]+\.\w+$", regex=True, na=False
)

print("=== Email không hợp lệ ===")
print(df.loc[~email_mask, ["student_id", "email"]])

# Chuẩn hóa số điện thoại (chỉ giữ lại chữ số)
df["phone"] = (
    df["phone"]
    .astype("string")
    .str.replace(r"\D", "", regex=True)
)

print("\n=== Dữ liệu sau khi chuẩn hóa ===")
print(df[["full_name", "email", "phone"]].head())

# Lưu kết quả
df.to_csv("student_performance_clean_step6.csv",
          index=False, encoding="utf-8-sig")