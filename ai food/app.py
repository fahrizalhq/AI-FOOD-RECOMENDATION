import glob
import os

import pandas as pd
import streamlit as st

import config
import ui
from evaluate import compare_models, sweep_weight
from recommender import FoodRecommender, load_data, preprocess

# Logo: taruh file gambarnya satu folder dengan app.py (nama di bawah boleh kamu ubah)
def _cari(*pola):
    """Cari file gambar pertama yang cocok dengan salah satu pola (di folder yang sama dengan app.py)."""
    folder = os.path.dirname(os.path.abspath(__file__))
    for p in pola:
        hit = sorted(glob.glob(os.path.join(folder, p)))
        if hit:
            return hit[0]
    return None


LOGO = _cari("logo.*", "logo*ai*.*", "*logo*.jp*g", "*logo*.png")
LATAR = _cari("latar.*", "*latar*.jp*g", "*latar*.png")
st.set_page_config(page_title="AI FOOD", page_icon=LOGO or "🍜", layout="wide")
st.markdown(ui.CSS, unsafe_allow_html=True)
st.markdown(ui.latar_halaman(LATAR), unsafe_allow_html=True)

# ---------- Data ----------
st.sidebar.markdown(ui.sidebar_head(), unsafe_allow_html=True)
df = load_data()

# ---------- Pengaturan model ----------
st.sidebar.header("Model")
method = st.sidebar.radio(
    "Algoritma", ["cosine", "knn"], index=["cosine", "knn"].index(config.METHOD),
    format_func=lambda x: {"cosine": "Cosine Similarity", "knn": "K-Nearest Neighbors"}[x])
knn_metric = config.KNN_METRIC
if method == "knn":
    knn_metric = st.sidebar.selectbox("Metrik jarak KNN", ["cosine", "euclidean"])
use_numeric = st.sidebar.checkbox("hitung kandungan gizi", config.USE_NUMERIC)
num_weight = st.sidebar.slider("Pengaruh gizi", 0.0, 1.0, float(config.NUM_WEIGHT), 0.05,
                               disabled=not use_numeric,
                               help="0 = hanya bahan dan rasa, 1 = gizi sama pentingnya dengan bahan.")
n = st.sidebar.slider("Jumlah rekomendasi", 1, 10, config.TOP_N)

# ---------- Filter ----------
st.sidebar.header("Filter")
veg = st.sidebar.checkbox("Hanya vegetarian")
kal_max = int(df["kalori"].max())
max_kal = st.sidebar.slider("Kalori maksimum per porsi", 50, kal_max, kal_max, 10)
semua_alergi = sorted({a.strip() for x in df["alergi"] for a in str(x).split(";")
                       if a.strip() not in ("", "-")})
alergi = st.sidebar.multiselect("Hindari alergen", semua_alergi)
filters = dict(vegetarian_only=veg, max_kalori=max_kal, alergi=alergi)


@st.cache_resource
def get_model(_df, key, method, use_numeric, num_weight, knn_metric):
    return FoodRecommender(_df, method=method, use_numeric=use_numeric,
                           num_weight=num_weight, knn_metric=knn_metric)


kunci = (len(df), tuple(df.columns), int(pd.util.hash_pandas_object(df, index=True).sum()))
model = get_model(df, kunci, method, use_numeric, num_weight, knn_metric)


def bahan_set(idx) -> set:
    return {b.strip() for b in str(model.df.at[idx, "bahan"]).split(",") if b.strip()}


def tampilkan(recs, sama_fn, mode="sama", acuan_idx=None):
    if acuan_idx is not None:  # menu favorit yang dipilih tampil dulu, di atas rekomendasi
        st.markdown(ui.kartu(0, model.df.loc[acuan_idx], 1.0, set(), acuan=True), unsafe_allow_html=True)
    if recs.empty:
        st.markdown(ui.petunjuk("Tidak ada menu yang cocok",
                                "Longgarkan filter kalori atau alergen di panel kiri, lalu coba lagi."),
                    unsafe_allow_html=True)
        return
    
    html = "".join(ui.kartu(i, model.df.loc[r["idx"]], r["skor"], sama_fn(r["idx"]), mode)
                   for i, (_, r) in enumerate(recs.iterrows(), start=1))
    st.markdown(html, unsafe_allow_html=True)


# ---------- Tampilan ----------
st.markdown(ui.brand(LOGO), unsafe_allow_html=True)
st.markdown(ui.hero(len(df), df["kategori"].nunique()), unsafe_allow_html=True)
tab1, tab2, tab3 = st.tabs(["Dari menu favorit", "Dari bahan atau rasa", "Evaluasi model"])

with tab1:
    jumlah = df["kategori"].value_counts()
    c_kat, c_menu = st.columns(2)
    kat = c_kat.selectbox("1. Pilih kategori", sorted(df["kategori"].unique()), index=None,
                          placeholder="Pilih kategori makanan",
                          format_func=lambda k: f"{k} ({jumlah[k]} menu)")
    daftar = sorted(df.loc[df["kategori"] == kat, "nama"]) if kat else []
    pilih = c_menu.selectbox("2. Pilih menu favoritmu", daftar, index=None, key=f"menu_{kat}",
                             disabled=kat is None,
                             placeholder="Pilih kategori dulu" if kat is None else f"Pilih menu {kat}")
    if pilih:
        i = int(model.df.index[model.df["nama"] == pilih][0])
        acuan = bahan_set(i)
        tampilkan(model.recommend(pilih, n=n, **filters), lambda j: bahan_set(j) & acuan, acuan_idx=i)
    elif kat:
        st.markdown(ui.petunjuk(f"Kategori {kat}", f"Ada {jumlah[kat]} menu {kat}. Pilih salah satu sebagai acuan.",
                                kategori=kat), unsafe_allow_html=True)
   

with tab2:
    q = st.text_input("Bahan atau rasa yang kamu inginkan",
                      placeholder="Contoh: pedas ayam santan")
    if q.strip():
        kata = set(preprocess(q).split())
        sama = lambda j: {b for b in bahan_set(j) if kata & set(b.split())}
        tampilkan(model.recommend_query(q, n=n, **filters), sama, "cari")
    else:
        st.markdown(ui.petunjuk("Tulis apa yang ingin kamu makan",
                                "Pisahkan dengan spasi, misalnya: tahu kecap, ikan asam, atau telur balado."),
                    unsafe_allow_html=True)

with tab3:
    k = st.select_slider("Jumlah rekomendasi yang dinilai (K)", config.EVAL_K,
                         value=5 if 5 in config.EVAL_K else config.EVAL_K[0])
    c1, c2 = st.columns(2)
    if c1.button("Bandingkan model", type="primary"):
        with st.spinner("Menghitung..."):
            st.session_state["cmp"] = (k, compare_models(df, k))
    if c2.button("Uji pengaruh gizi", type="primary"):
        with st.spinner("Menghitung..."):
            st.session_state["swp"] = (k, sweep_weight(df, k))

    if "cmp" in st.session_state:
        kk, res = st.session_state["cmp"]
        col = f"Precision@{kk}"
        terbaik = res[col].idxmax()
        st.subheader("Perbandingan model")
        m1, m2, m3 = st.columns(3)
        m1.metric(f"Precision@{kk} terbaik", f"{res.loc[terbaik, col]:.3f}")
        m2.metric("Coverage", f"{res.loc[terbaik, 'Coverage']:.3f}")
        m3.metric("Diversity", f"{res.loc[terbaik, 'Diversity']:.3f}")
        st.caption(f"Model terbaik: {terbaik}")
        st.dataframe(res)
        st.bar_chart(res[[col]])
    if "swp" in st.session_state:
        kk, res = st.session_state["swp"]
        st.subheader("Pengaruh bobot gizi (Cosine)")
        st.dataframe(res)
        st.line_chart(res[[f"Precision@{kk}", "Diversity"]])


