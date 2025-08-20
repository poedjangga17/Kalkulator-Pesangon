
import streamlit as st
import pandas as pd

# Judul aplikasi
st.title("💼 Kalkulator Pesangon PHK")

st.markdown("Masukkan data berikut untuk menghitung pesangon sesuai ketentuan:")

# Input user
gaji_pokok = st.number_input("Gaji Pokok (Rp)", min_value=0, step=1000000, format="%d")
masa_kerja = st.number_input("Masa Kerja (Tahun)", min_value=0, step=1)
sisa_cuti = st.number_input("Sisa Cuti (Hari)", min_value=0, step=1)

if st.button("Hitung Pesangon"):
    # Perhitungan contoh sederhana (bisa disesuaikan dengan rumus Excel asli)
    pesangon = gaji_pokok * masa_kerja * 0.5  # contoh rumus
    uang_penghargaan = gaji_pokok * (masa_kerja // 3) * 0.2
    cuti = (gaji_pokok / 25) * sisa_cuti
    total = pesangon + uang_penghargaan + cuti

    st.subheader("📊 Hasil Perhitungan")
    data = {
        "Komponen": ["Pesangon", "Uang Penghargaan", "Penggantian Cuti", "Total"],
        "Nilai (Rp)": [pesangon, uang_penghargaan, cuti, total]
    }
    df = pd.DataFrame(data)
    st.table(df)

    st.success(f"Total Pesangon: Rp {total:,.0f}".replace(",", "."))
