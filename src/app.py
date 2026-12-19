
from merge_sort import merge_sort_iterative, merge_sort_recursive
from pathlib import Path
import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).parent
GRAPH_DIR = BASE_DIR / "graphs"

st.set_page_config(
    page_title="Merge Sort Analysis",
    page_icon="📊",
    layout="wide"
)

st.sidebar.title("Merge Sort Analysis")
st.sidebar.caption("Algorithm Performance Dashboard")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Benchmark Utama",
        "Benchmark Dataset",
        "Benchmark Cases",
        "Visualisasi Grafik"
    ]
)

st.sidebar.divider()
st.sidebar.caption("AKA Project | Merge Sort Iterative vs Recursive")


def tampilkan_csv(nama_file):
    file_path = BASE_DIR / nama_file

    if file_path.exists():
        df = pd.read_csv(file_path)
        st.dataframe(df, use_container_width=True)
    else:
        st.warning(f"File {nama_file} tidak ditemukan.")


def tampilkan_grafik(nama_file, judul):
    file_path = GRAPH_DIR / nama_file

    if file_path.exists():
        st.subheader(judul)
        st.image(str(file_path), use_container_width=True)
    else:
        st.warning(f"Grafik {nama_file} tidak ditemukan.")


if menu == "Overview":

    st.title("Merge Sort Analysis Dashboard")

    st.write(
        "Aplikasi analisis dan perbandingan performa "
        "algoritma Merge Sort Iterative dan Recursive."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Algoritma", "Merge Sort")

    with col2:
        st.metric("Metode", "Iterative vs Recursive")

    with col3:
        st.metric("Dataset", "Amazon Delivery")

    st.divider()

    st.subheader("Project Description")

    st.write(
        "Proyek ini membandingkan efisiensi algoritma "
        "Merge Sort Iterative dan Recursive melalui "
        "pengujian ukuran input, dataset Amazon Delivery, "
        "serta kondisi input yang berbeda."
    )

    st.divider()

    st.subheader("Preview Hasil Sorting")

    dataset_path = BASE_DIR / "dataset" / "amazon_delivery_cleaned.xlsx"

    if dataset_path.exists():

        try:
            df = pd.read_excel(dataset_path)

            if "delivery_time" in df.columns:

                df["delivery_time"] = pd.to_numeric(
                    df["delivery_time"],
                    errors="coerce"
                )

                df = df.dropna(subset=["delivery_time"]).reset_index(drop=True)

                values = [
                    (df.loc[i, "delivery_time"], i)
                    for i in range(len(df))
                ]

                sorted_values = merge_sort_iterative(values.copy())

                sorted_indices = [
                    item[1] for item in sorted_values
                ]

                df_sorted = df.iloc[sorted_indices].reset_index(drop=True)

                st.success(
                    "Data berhasil diurutkan menggunakan Merge Sort Iterative."
                )

                st.metric("Total Data", len(df_sorted))

                st.dataframe(
                    df_sorted.head(20),
                    use_container_width=True,
                    hide_index=True
                )

                st.caption(
                    "Urutan ascending berdasarkan delivery_time."
                )

            else:
                st.error("Kolom delivery_time tidak ditemukan.")

        except Exception as e:
            st.error(f"Gagal memproses dataset: {e}")

    else:
        st.error(f"Dataset tidak ditemukan: {dataset_path}")

    st.divider()

    st.subheader("Dataset")

    st.write("Amazon Delivery Dataset")

    st.info(
        "Gunakan menu navigasi di sebelah kiri "
        "untuk melihat hasil benchmark dan grafik."
    )


elif menu == "Benchmark Utama":

    st.title("Benchmark Utama")

    st.write(
        "Perbandingan running time Merge Sort Iterative "
        "dan Recursive berdasarkan ukuran input."
    )

    tampilkan_csv("results.csv")

    st.divider()

    tampilkan_grafik(
        "merge_sort_comparison.png",
        "Merge Sort Comparison"
    )


elif menu == "Benchmark Dataset":

    st.title("Benchmark Dataset")

    st.write(
        "Hasil pengujian algoritma menggunakan "
        "Amazon Delivery Dataset."
    )

    tampilkan_csv("results_dataset.csv")


elif menu == "Benchmark Cases":

    st.title("Benchmark Cases")

    st.write(
        "Perbandingan performa algoritma pada "
        "kondisi input Sorted, Random, dan Reverse Sorted."
    )

    tampilkan_csv("results_cases.csv")

    st.divider()

    tampilkan_grafik(
        "Best_Case_Sorted.png",
        "Best Case - Sorted"
    )

    tampilkan_grafik(
        "Average_Case_Random.png",
        "Average Case - Random"
    )

    tampilkan_grafik(
        "Worst_Case_Reverse_Sorted.png",
        "Worst Case - Reverse Sorted"
    )


elif menu == "Visualisasi Grafik":

    st.title("Visualisasi Grafik")

    tampilkan_grafik(
        "merge_sort_comparison.png",
        "Merge Sort Comparison"
    )

    tampilkan_grafik(
        "Best_Case_Sorted.png",
        "Best Case - Sorted"
    )

    tampilkan_grafik(
        "Average_Case_Random.png",
        "Average Case - Random"
    )

    tampilkan_grafik(
        "Worst_Case_Reverse_Sorted.png",
        "Worst Case - Reverse Sorted"
    )
