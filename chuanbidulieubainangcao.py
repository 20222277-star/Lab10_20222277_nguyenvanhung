import pandas as pd
import numpy as np
import re

# Đọc dữ liệu đã làm sạch
df = pd.read_csv("student_performance_clean.csv", encoding="utf-8-sig")

print("=== Dữ liệu ban đầu ===")
print(df.head())