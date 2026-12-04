"""
VERSI SEDERHANA - 1 file, memenuhi semua kriteria tugas.
Jalankan:  python -m streamlit run app_sederhana.py
Butuh:     data/makanan.csv (kolom: nama, kategori, bahan, cita_rasa, kalori, protein, lemak, karbohidrat, vegetarian)
"""
import numpy as np
import pandas as pd
import streamlit as st
from scipy.sparse import hstack, csr_matrix
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import MinMaxScaler

NUM = ["kalori", "protein", "lemak", "karbohidrat"]   # fitur angka (nutrisi)


# ============ 1. DATASET ============
@st.cache_data
def load_data():
    df = pd.read_csv("data/makanan.csv")
    df = df.drop_duplicates("nama").dropna(subset=["nama", "bahan"]).reset_index(drop=True)
    return df


# ============ 2. CONTENT-BASED FILTERING (TF-IDF + Cosine / KNN) ============
@st.cache_data
def similarity(method, use_num, w, include_kategori=True):
    """Hitung matriks kemiripan antar makanan (baris i = kemiripan makanan i ke semua makanan)."""
    df = load_data()
    teks = df["bahan"] + " " + df["cita_rasa"]
    if include_kategori:
        teks = teks + " " + df["kategori"]
    X = TfidfVectorizer().fit_transform(teks.str.lower())          # teks -> angka
    if use_num:                                                    # tambah fitur nutrisi
        angka = MinMaxScaler().fit_transform(df[NUM]) * w
        X = hstack([X, csr_matrix(angka)]).tocsr()

    if method == "Cosine Similarity":
        return cosine_similarity(X)
    # KNN dengan jarak Euclidean -> diubah jadi skor kemiripan 0..1
    dist, idx = NearestNeighbors(n_neighbors=len(df)).fit(X).kneighbors(X)
    S = np.zeros((len(df), len(df)))
    for r in range(len(df)):
        S[r, idx[r]] = 1 / (1 + dist[r])
    return S


# ============ 3. TOP-N RECOMMENDATION ============
def top_n(S, df, nama, n, veg=False, max_kal=None):
    i = df.index[df["nama"] == nama][0]
    skor = S[i].copy()
    skor[i] = -1                                   # jangan rekomendasikan dirinya sendiri
    hasil = df.assign(skor=skor)
    if veg:
        hasil = hasil[hasil["vegetarian"] == "ya"]
    if max_kal:
        hasil = hasil[hasil["kalori"] <= max_kal]
    return hasil.sort_values("skor", ascending=False).head(n)


# ============ 4. PENGUJIAN & EVALUASI ============
def precision_at_k(S, df, k):
    """Relevan = kategori sama dengan makanan yang dicari (leave-one-out)."""
    hasil = []
    for i in range(len(df)):
        skor = S[i].copy()
        skor[i] = -1
        top = np.argsort(-skor)[:k]
        hasil.append((df["kategori"].values[top] == df["kategori"].values[i]).mean())
    return round(float(np.mean(hasil)), 3)


# ============ 5. INTERFACE STREAMLIT ============
st.set_page_config(page_title="Food Recommender", page_icon="🍜")
st.title(" AI Food Recommendation System")
st.caption("Content-Based Filtering • TF-IDF • Cosine Similarity / KNN")

df = load_data()
tab1, tab2, tab3 = st.tabs(["🍽️ Rekomendasi", "📊 Evaluasi & Analisis", "📋 Dataset"])

# ---- Tab 1: rekomendasi interaktif ----
with tab1:
    c1, c2 = st.columns(2)
    method = c1.radio("Algoritma", ["Cosine Similarity", "KNN (Euclidean)"])
    n = c2.slider("Jumlah rekomendasi (Top-N)", 1, 10, 5)
    use_num = st.checkbox("Pakai fitur nutrisi", True)
    w = st.slider("Bobot nutrisi", 0.0, 1.0, 0.5, 0.1, disabled=not use_num)
    veg = st.checkbox("Vegetarian saja")
    max_kal = st.slider("Maksimal kalori", 50, int(df["kalori"].max()), int(df["kalori"].max()), 10)

    pilih = st.selectbox("Pilih makanan yang kamu suka", sorted(df["nama"]))
    if st.button("Rekomendasikan"):
        S = similarity(method, use_num, w)
        rek = top_n(S, df, pilih, n, veg, max_kal)
        if rek.empty:
            st.warning("Tidak ada hasil, longgarkan filternya.")
        for _, r in rek.iterrows():
            with st.container(border=True):
                a, b = st.columns([3, 1])
                a.subheader(r["nama"])
                a.write(f"**{r['kategori']}** • {r['cita_rasa']} • {int(r['kalori'])} kkal")
                a.caption("Bahan: " + r["bahan"])
                b.metric("Kemiripan", f"{r['skor']:.2f}")

# ---- Tab 2: evaluasi + analisis + perbaikan ----
with tab2:
    k = st.select_slider("K untuk Precision@K", [3, 5, 10], value=5)
    # include_kategori=False -> kategori tidak dipakai sebagai fitur (hindari kebocoran label)
    konfigurasi = {
        "TF-IDF + Cosine": ("Cosine Similarity", False, 0.0),
        "TF-IDF + Nutrisi + Cosine": ("Cosine Similarity", True, 0.5),
        "TF-IDF + KNN (Euclidean)": ("KNN (Euclidean)", False, 0.0),
        "TF-IDF + Nutrisi + KNN (Euclidean)": ("KNN (Euclidean)", True, 0.5),
    }
    tabel = pd.Series({nama: precision_at_k(similarity(m, u, w_, False), df, k)
                       for nama, (m, u, w_) in konfigurasi.items()},
                      name=f"Precision@{k}").to_frame()
    st.subheader("Perbandingan model")
    st.dataframe(tabel, use_container_width=True)
    st.bar_chart(tabel)
    terbaik = tabel[f"Precision@{k}"].idxmax()
    st.success(f"Model terbaik pada K={k}: **{terbaik}** "
               f"(Precision@{k} = {tabel.loc[terbaik].iloc[0]})")

    st.subheader("Perbaikan: pengaruh bobot nutrisi (Cosine)")
    sweep = pd.Series({w_: precision_at_k(similarity("Cosine Similarity", True, w_, False), df, k)
                       for w_ in [0.0, 0.25, 0.5, 0.75, 1.0]}, name=f"Precision@{k}")
    st.line_chart(sweep)
    st.caption("Relevan = kategori sama dengan makanan yang dicari. "
               "Gunakan hasil ini untuk memilih bobot terbaik.")

# ---- Tab 3: dataset ----
with tab3:
    st.dataframe(df, use_container_width=True)
    st.caption(f"{len(df)} menu")
