import streamlit as st
import pandas as pd
import time

from src.binary_search_iterative import binary_search_iterative
from src.binary_search_recursive import binary_search_recursive


st.set_page_config(
    page_title="Binary Search FIFA 23",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ Binary Search Analysis - FIFA 23")
st.write("Dashboard analisis algoritma Binary Search Iterative dan Recursive.")


@st.cache_data
def load_data():
    df = pd.read_excel("dataset/FIFA23_official_data_cleaned_sorted.xlsx")
    benchmark = pd.read_csv("results/benchmark_results.csv")
    return df, benchmark


df, benchmark = load_data()
overall = df["overall"].tolist()


tab1, tab2 = st.tabs(["Player Search", "Benchmark Analysis"])


with tab1:
    st.header("Pencarian Pemain FIFA 23")

    metode = st.selectbox(
        "Pilih Algoritma",
        ["Binary Search Iterative", "Binary Search Recursive"]
    )

    target = st.number_input(
        "Masukkan Overall Pemain",
        min_value=int(df["overall"].min()),
        max_value=int(df["overall"].max()),
        value=80,
        step=1
    )

    if st.button("Cari Pemain"):
        start = time.perf_counter_ns()

        if metode == "Binary Search Iterative":
            index = binary_search_iterative(overall, target)
        else:
            index = binary_search_recursive(
                overall, target, 0, len(overall) - 1
            )

        execution_time = (time.perf_counter_ns() - start) / 1_000_000

        if index != -1:
            st.success("Pemain ditemukan!")

            st.metric("Execution Time", f"{execution_time:.6f} ms")

            st.dataframe(
                df.iloc[[index]][["name", "age", "nationality", "club", "position", "overall"]],
                use_container_width=True
            )
        else:
            st.error("Pemain dengan Overall tersebut tidak ditemukan.")


with tab2:
    st.header("Benchmark Analysis")

    case = st.selectbox(
        "Pilih Skenario Benchmark",
        ["Best Case", "Average Case", "Worst Case"]
    )

    data = benchmark[benchmark["case"] == case]

    st.line_chart(
        data.set_index("dataset_size")[[
            "iterative_avg_ms",
            "recursive_avg_ms"
        ]],
        x_label="Dataset Size",
        y_label="Execution Time (ms)"
    )

    st.subheader("Benchmark Results")

    st.dataframe(
        data,
        use_container_width=True
    )

    st.caption(
        "Grafik membandingkan waktu eksekusi Binary Search Iterative "
        "dan Recursive berdasarkan ukuran dataset."
    )
