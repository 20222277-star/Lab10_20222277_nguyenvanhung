import pandas as pd
import numpy as np

# Đọc dữ liệu
df = pd.read_csv("student_performance_dirty.csv")

# Chuẩn hóa tên lớp
df["class_name"] = (
    df["class_name"]
    .astype(str)
    .str.replace("-", " ", regex=False)
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
    .str.upper()
    .replace({
        "CNTT1": "CNTT 1",
        "CNTT2": "CNTT 2",
        "CNTT3": "CNTT 3"
    })
)

# Chuẩn hóa giới tính
df["gender"] = (
    df["gender"]
    .astype("string")
    .str.strip()
    .str.lower()
    .replace({
        "nam": "Nam",
        "nữ": "Nữ",
        "nu": "Nữ"
    })
)

print("=== Sau khi chuẩn hóa ===")
print(df[["class_name", "gender"]])

# Lưu kết quả
df.to_csv("student_performance_clean_step2.csv",
          index=False, encoding="utf-8-sig")