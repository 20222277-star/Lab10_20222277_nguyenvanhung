import pandas as pd
import matplotlib.pyplot as plt

# Đọc dữ liệu
df = pd.read_csv("student_performance_step3.csv", encoding="utf-8-sig")

# Tạo bản sao dữ liệu
df_mean = df.copy()
df_median = df.copy()

# Điền giá trị thiếu bằng Mean
df_mean["score_python"] = df_mean["score_python"].fillna(
    df_mean["score_python"].mean()
)

# Điền giá trị thiếu bằng Median
df_median["score_python"] = df_median["score_python"].fillna(
    df_median["score_python"].median()
)

# So sánh thống kê
comparison = pd.DataFrame({
    "Phuong_phap": ["Mean", "Median"],
    "Gia_tri_trung_binh": [
        df_mean["score_python"].mean(),
        df_median["score_python"].mean()
    ],
    "Do_lech_chuan": [
        df_mean["score_python"].std(),
        df_median["score_python"].std()
    ]
})

print("=== So sánh Mean và Median ===")
print(comparison)

# Vẽ biểu đồ
plt.figure()
plt.hist(df_mean["score_python"], alpha=0.5, label="Mean")
plt.hist(df_median["score_python"], alpha=0.5, label="Median")
plt.title("So sánh phân bố score_python")
plt.xlabel("Score Python")
plt.ylabel("Tần suất")
plt.legend()
plt.show()