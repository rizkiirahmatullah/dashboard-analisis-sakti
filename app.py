import streamlit as st
import pandas as pd
import plotly.express as px

# --- 1. SETUP HALAMAN WEB ---
st.set_page_config(page_title="Dashboard Analisis", layout="wide")

# Judul Besar dan Sub-judul
st.title("🚀 Aplikasi Analisis Data Pro - Versi 1.0")
st.markdown("### Selamat Datang, Bos! Silakan upload data Excel/CSV kamu.")

# --- 2. FITUR UPLOAD FILE ---
# Membuat kotak untuk upload file di Sidebar (menu kiri)
st.sidebar.header("📂 Panel Kontrol")
uploaded_file = st.sidebar.file_uploader("Upload file kamu di sini:", type=["csv", "xlsx"])

# --- 3. LOGIKA UTAMA (Jika file sudah diupload) ---
if uploaded_file is not None:
    # Cek tipe file, lalu baca datanya
    try:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
            
        st.success("✅ File berhasil dibaca! Siap tempur!")

        # Tampilkan Data Mentah (Tabel)
        st.write("### 📊 Preview Data Kamu:")
        st.dataframe(df)

        # Tampilkan Statistik Dasar (Info Kolom)
        st.write("### 🧮 Statistik Singkat:")
        col1, col2 = st.columns(2)
        with col1:
            st.info(f"Jumlah Baris Data: {df.shape[0]}")
        with col2:
            st.info(f"Jumlah Kolom Data: {df.shape[1]}")

        # --- 4. FITUR GRAFIK INTERAKTIF ---
        st.markdown("---")
        st.header("📈 Buat Grafik Sendiri")
        
        # Pilihan untuk sumbu X dan Y grafik
        # Kita ambil nama-nama kolom dari data yang diupload
        kolom_pilihan = df.columns.tolist()
        
        c1, c2, c3 = st.columns(3)
        with c1:
            x_axis = st.selectbox("Pilih Sumbu X (Mendatar)", kolom_pilihan)
        with c2:
            y_axis = st.selectbox("Pilih Sumbu Y (Tegak - Angka)", kolom_pilihan)
        with c3:
            tipe_grafik = st.selectbox("Pilih Tipe Grafik", ["Bar Chart (Batang)", "Line Chart (Garis)", "Scatter Plot (Titik)"])

        # Tombol untuk generate grafik
        if st.button("🔥 Tampilkan Grafik!"):
            st.write(f"Menampilkan grafik: {x_axis} vs {y_axis}")
            
            if tipe_grafik == "Bar Chart (Batang)":
                fig = px.bar(df, x=x_axis, y=y_axis, title=f"Grafik {x_axis} vs {y_axis}")
            elif tipe_grafik == "Line Chart (Garis)":
                fig = px.line(df, x=x_axis, y=y_axis, title=f"Tren {x_axis} vs {y_axis}")
            else:
                fig = px.scatter(df, x=x_axis, y=y_axis, title=f"Sebaran {x_axis} vs {y_axis}")
            
            st.plotly_chart(fig, use_container_width=True)

    except Exception as e:
        st.error(f"halo ada error nih: {e}")

else:
    # Tampilan jika belum ada file yang diupload
    st.info("👈 Menunggu file... Upload file Excel atau CSV di menu sebelah kiri ya!")
    st.write("Belum punya data? Coba bikin Excel sederhana isi: Nama, Penjualan, Bulan.")

# --- FOOTER ---
st.markdown("---")
st.caption("Dibuat dengan 🔥 oleh ikyy&partner")