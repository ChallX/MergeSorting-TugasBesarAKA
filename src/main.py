import pandas as pd
from binary_search_iterative import binary_search_iterative
from binary_search_recursive import binary_search_recursive

file_path = "dataset/FIFA23_official_data_cleaned_sorted.xlsx"

df = pd.read_excel(file_path)

overall = df["overall"].tolist()

print("===== BINARY SEARCH FIFA 23 =====")
print("1. Binary Search Iterative")
print("2. Binary Search Recursive")

pilihan = int(input("Pilih metode pencarian: "))

target = int(input("Masukkan overall pemain yang dicari: "))

if pilihan == 1:
    index = binary_search_iterative(overall, target)
elif pilihan == 2:
    index = binary_search_recursive(overall, target, 0, len(overall) - 1)
else:
    index = -1
    print("Pilihan metode tidak valid!")

if index != -1:
    print("Pemain ditemukan!")
    print(df.iloc[index])
elif pilihan == 1 or pilihan == 2:
    print("Pemain tidak ditemukan!")
