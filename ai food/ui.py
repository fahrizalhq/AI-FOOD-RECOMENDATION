"""Komponen tampilan (HTML + CSS) untuk aplikasi Streamlit. Tidak berisi logika model."""
from html import escape

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700&family=Figtree:wght@400;500;600&display=swap');
:root{
  --daun:#1F4D3A; --daun-2:#2F6B4F; --daun-pucat:#E8EEE4;
  --kunyit:#E9A820; --kunyit-pucat:#FBEFCB; --kunyit-tua:#7A5400;
  --tinta:#17231D; --abu:#34433B; --garis:#D8E0D5; --kertas:#F5F7F2; --sambal:#B8321F;
  --display:'Bricolage Grotesque','Segoe UI',system-ui,sans-serif;
  --teks:'Figtree','Segoe UI',system-ui,sans-serif;
}
/* font Figtree hanya untuk elemen buatan sendiri; widget & ikon bawaan Streamlit tidak disentuh */
.hero, .hasil, .petunjuk, .sumber{ font-family: var(--teks); }
/* jaga font ikon bawaan Streamlit (mis. panah buka/tutup panel) */
[data-testid="stIconMaterial"], span[class*="material-symbols"], span[class*="MaterialSymbols"]{
  font-family: "Material Symbols Rounded", "Material Symbols Outlined" !important; }
.block-container { padding-top: 2rem; max-width: 1080px; }
header[data-testid="stHeader"] { background: transparent; }

/* ---------- hero ---------- */
.hero{ background:var(--daun); color:#F5F7F2; border-radius:22px; padding:2.8rem 2.4rem 2.6rem; margin-bottom:1.4rem;
       background-size:cover; background-position:center; }
.hero h1{ font-family:var(--display); font-weight:700; font-size:2.5rem; line-height:1.1; margin:0 0 .7rem;
          letter-spacing:-.02em; color:#F5F7F2; max-width:20ch; }
.hero p{ margin:0; font-size:1.02rem; line-height:1.55; color:#DCE9DF; max-width:58ch; }
.hero b{ color:var(--kunyit); font-weight:600; }

/* ---------- kartu hasil ---------- */
.hasil{ display:flex; gap:1.2rem; background:#fff; border:1px solid var(--garis); border-radius:14px;
        padding:1.15rem 1.3rem; margin:0 0 .85rem; align-items:flex-start; }
.hasil.acuan{ border:2px solid var(--kunyit); background:#FFFDF5; }
.hasil.acuan .urut{ font-size:1.5rem; color:var(--kunyit); }
.lencana.pilihan{ background:var(--kunyit-pucat); color:var(--kunyit-tua); font-weight:600; }
.hasil .urut{ font-family:var(--display); font-weight:700; font-size:2rem; line-height:1; color:var(--daun-2); min-width:1.6rem; }
.hasil .isi{ flex:1; min-width:0; }
.hasil .judul{ display:flex; flex-wrap:wrap; align-items:center; gap:.5rem; margin-bottom:.55rem; }
.hasil h3{ font-family:var(--display); font-weight:600; font-size:1.2rem; margin:0; color:var(--tinta); letter-spacing:-.01em; }
.lencana{ font-size:.78rem; font-weight:500; padding:.12rem .55rem; border-radius:999px; background:var(--daun-pucat); color:var(--daun); }
.lencana.veg{ background:#DDF0DC; color:#1C5B2A; }
.gizi{ display:flex; flex-wrap:wrap; margin:0 0 .75rem; font-size:.88rem; color:var(--abu); }
.gizi span{ padding-right:.9rem; margin-right:.9rem; border-right:1px solid var(--garis); }
.gizi span:last-child{ border-right:0; margin-right:0; padding-right:0; }
.gizi b{ color:var(--tinta); font-weight:600; }
.ketbahan{ font-size:.84rem; color:var(--abu); margin:0 0 .4rem; }
.ketbahan b{ color:var(--tinta); font-weight:600; }
.bahan{ display:flex; flex-wrap:wrap; gap:.35rem; }
.bahan i{ font-style:normal; font-size:.82rem; padding:.16rem .6rem; border-radius:999px; border:1px solid var(--garis); color:var(--abu); background:#fff; }
.bahan i.sama{ background:var(--kunyit-pucat); border-color:var(--kunyit); color:var(--kunyit-tua); font-weight:600; }
.bahan em{ font-style:normal; font-size:.82rem; color:var(--abu); align-self:center; padding-left:.2rem; }
.catatan{ margin-top:.65rem; font-size:.84rem; color:var(--abu); }
.catatan b{ color:var(--sambal); font-weight:600; }
.skor{ text-align:right; min-width:92px; }
.skor .angka{ font-family:var(--display); font-weight:700; font-size:1.9rem; line-height:1; color:var(--tinta); }
.skor .label{ font-size:.78rem; color:var(--abu); margin:.2rem 0 .5rem; }
.skor .bar{ height:6px; background:var(--daun-pucat); border-radius:3px; overflow:hidden; }
.skor .bar div{ height:100%; background:var(--daun-2); border-radius:3px; }
.skor .teks{ min-width:92px; }
.petunjuk{ background:rgba(255,255,255,.96); color:var(--tinta); border:1px dashed var(--garis); border-radius:14px; padding:1.2rem 1.4rem; color:var(--abu); font-size:.95rem; line-height:1.55; }
.petunjuk b{ color:var(--tinta); }
.petunjuk.berfoto{ display:flex; align-items:center; justify-content:space-between; gap:1.2rem; }
.petunjuk .foto-kat{ width:130px; height:100px; flex:none; border-radius:12px; background-size:cover; background-position:center; border:1px solid var(--garis); box-shadow:0 2px 8px rgba(23,35,29,.15); }
.sumber{ font-size:.85rem; color:var(--abu); line-height:1.55; border-left:3px solid var(--kunyit); padding-left:.9rem; margin-top:1rem; }

/* ---------- logo + nama aplikasi (bagian atas halaman utama) ---------- */
.brand{ display:flex; align-items:center; gap:1.2rem; margin:0 0 1.2rem; font-family:var(--teks); }
.brand img, .brand .tile{ width:96px; height:96px; border-radius:24px; flex:none; }
.brand img{ object-fit:cover; display:block; }
.brand .tile{ background:var(--daun); display:flex; align-items:center; justify-content:center; font-size:2.8rem; }
.brand .nama{ font-family:var(--display); font-weight:700; font-size:1.8rem; line-height:1.1; color:var(--tinta); letter-spacing:-.01em; }
.brand .sub{ font-size:1rem; color:var(--abu); margin-top:.3rem; }

/* ---------- widget bawaan Streamlit ---------- */
[data-testid="stSidebar"]{ background:var(--daun-pucat); border-right:1px solid var(--garis); }
[data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3{ font-family:var(--display); letter-spacing:-.01em; }
.stTabs [data-baseweb="tab-list"]{ gap:.3rem; border-bottom:1px solid var(--garis); }
.stTabs [data-baseweb="tab"]{ font-weight:500; color:var(--abu); padding:.55rem .9rem; }
.stTabs [aria-selected="true"]{ color:var(--daun) !important; }
.stTabs [data-baseweb="tab-highlight"]{ background:var(--kunyit) !important; height:3px; }
div.stButton > button[kind="primary"], div.stButton > button[data-testid="stBaseButton-primary"]{
  background:var(--daun); border:0; color:#fff; border-radius:10px; font-weight:600; padding:.5rem 1.2rem; }
div.stButton > button[kind="primary"]:hover, div.stButton > button[data-testid="stBaseButton-primary"]:hover{ background:var(--daun-2); color:#fff; }
div.stButton > button:focus-visible{ outline:3px solid var(--kunyit); outline-offset:2px; }
[data-testid="stMetric"]{ background:#fff; border:1px solid var(--garis); border-radius:14px; padding:.9rem 1.1rem; }
[data-testid="stMetricLabel"]{ color:var(--abu); }

/* ---------- keterbacaan di atas foto latar: teks hitam tebal, tanpa kotak ---------- */
:root{ --hitam:#000; --glow:0 1px 2px rgba(255,255,255,.85); }
/* tab (selector dibuat longgar supaya cocok di berbagai versi Streamlit) */
[data-testid="stTabs"] [role="tablist"], .stTabs [role="tablist"]{ border-bottom:2px solid #000 !important; }
[data-testid="stTabs"] button[role="tab"], .stTabs button[role="tab"],
[data-testid="stTabs"] button[role="tab"] *, .stTabs button[role="tab"] *{
  color:#000 !important; font-weight:700 !important; font-size:1.02rem !important; text-shadow:var(--glow) !important; opacity:1 !important; }
[data-testid="stTabs"] button[role="tab"][aria-selected="true"], .stTabs button[role="tab"][aria-selected="true"]{
  border-bottom:3px solid #000 !important; }
/* label widget */
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] *, label, label *{
  color:#000 !important; font-weight:700 !important; font-size:1rem !important; text-shadow:var(--glow); background:transparent !important; }
[data-testid="stSidebar"] label, [data-testid="stSidebar"] label *, [data-testid="stSidebar"] [data-testid="stWidgetLabel"] *{ text-shadow:none; }
/* dropdown: putih pekat, garis hitam tipis, teks hitam tebal */
[data-testid="stSelectbox"] [data-baseweb="select"] > div, [data-testid="stSelectbox"] div[role="combobox"],
[data-testid="stMultiSelect"] [data-baseweb="select"] > div,
div[data-baseweb="select"] > div, div[data-baseweb="input"], div[data-baseweb="base-input"]{
  background:#fff !important; border:1px solid #000 !important; border-radius:10px !important; box-shadow:none !important; }
[data-testid="stSelectbox"] [data-baseweb="select"] *, [data-testid="stMultiSelect"] [data-baseweb="select"] *,
div[data-baseweb="select"] *, [data-testid="stTextInput"] input{
  color:#000 !important; -webkit-text-fill-color:#000 !important; font-weight:700 !important; opacity:1 !important; text-shadow:none !important; }
[data-testid="stSelectbox"] [data-baseweb="select"] div, div[data-baseweb="select"] div{ background-color:transparent; }
div[data-baseweb="select"] svg{ fill:#000 !important; color:#000 !important; opacity:1 !important; }
div[data-baseweb="select"] input::placeholder, [data-testid="stTextInput"] input::placeholder{
  color:#222 !important; -webkit-text-fill-color:#222 !important; opacity:1 !important; font-weight:600 !important; }
[data-testid="stTextInput"] input{ background:#fff !important; }
/* daftar pilihan yang terbuka */
div[data-baseweb="popover"] ul, ul[data-baseweb="menu"], div[data-baseweb="popover"] [role="listbox"]{ background:#fff !important; border:1px solid #000 !important; }
div[data-baseweb="popover"] li, ul[data-baseweb="menu"] li, div[data-baseweb="popover"] [role="option"], div[data-baseweb="popover"] [role="option"] *{
  color:#000 !important; font-weight:700 !important; background:#fff !important; text-shadow:none !important; }
div[data-baseweb="popover"] li:hover, div[data-baseweb="popover"] [role="option"]:hover, div[data-baseweb="popover"] [aria-selected="true"]{ background:var(--kunyit-pucat) !important; }
/* teks biasa & keterangan */
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] *{ color:#000 !important; font-weight:600 !important; text-shadow:var(--glow); }
[data-testid="stMarkdownContainer"] > p{ color:#000; font-weight:500; text-shadow:var(--glow); }

/* tombol: teks putih polos (tanpa bayangan) */
button[kind="primary"], button[kind="primary"] *, [data-testid^="stBaseButton"] *{ text-shadow:none !important; font-weight:600 !important; }
button[kind="primary"] *, [data-testid="stBaseButton-primary"] *{ color:#fff !important; }
/* ---------- panel kiri: hijau daun polos, kontrol dalam kartu putih seragam ---------- */
[data-testid="stSidebar"]{ background:#1B4535 !important; border-right:3px solid var(--kunyit) !important; }
[data-testid="stSidebar"] *{ text-shadow:none !important; }
[data-testid="stSidebar"] [data-testid="stSidebarUserContent"], [data-testid="stSidebar"] section > div{ padding-left:1rem; padding-right:1rem; }
[data-testid="stSidebar"] [data-testid="stVerticalBlock"]{ gap:.7rem !important; }
/* semua kartu selebar panel, tinggi dan sudut sama */
[data-testid="stSidebar"] [data-testid="stElementContainer"]:has([data-testid="stSlider"], [data-testid="stCheckbox"],
  [data-testid="stRadio"], [data-testid="stMultiSelect"], [data-testid="stSelectbox"]){ width:100% !important; }
[data-testid="stSidebar"] [data-testid="stSlider"], [data-testid="stSidebar"] [data-testid="stCheckbox"],
[data-testid="stSidebar"] [data-testid="stRadio"], [data-testid="stSidebar"] [data-testid="stMultiSelect"], [data-testid="stSidebar"] [data-testid="stSelectbox"]{
  width:100% !important; box-sizing:border-box; background:#fff; border-radius:10px; padding:.7rem 1rem .6rem; margin:0; }
[data-testid="stSidebar"] [data-testid="stSlider"] *, [data-testid="stSidebar"] [data-testid="stCheckbox"] *,
[data-testid="stSidebar"] [data-testid="stRadio"] *, [data-testid="stSidebar"] [data-testid="stMultiSelect"] label, [data-testid="stSidebar"] [data-testid="stSelectbox"] label,
[data-testid="stSidebar"] [data-testid="stMultiSelect"] label *, [data-testid="stSidebar"] [data-testid="stSelectbox"] label *{ color:#0B140F !important; -webkit-text-fill-color:#0B140F !important; }
[data-testid="stSidebar"] [data-testid="stSlider"] [data-testid="stThumbValue"]{ font-weight:700 !important; }
/* kotak centang & radio: garis hitam tegas, ukuran sama */
[data-testid="stSidebar"] [data-baseweb="checkbox"] > span:first-of-type,
[data-testid="stSidebar"] [data-baseweb="radio"] > div:first-of-type, [data-testid="stSidebar"] [data-baseweb="radio"] > span:first-of-type{
  border:2px solid #0B140F !important; background-color:#fff !important; box-shadow:none !important; }
[data-testid="stSidebar"] [data-baseweb="checkbox"]:has(input:checked) > span:first-of-type,
[data-testid="stSidebar"] [data-baseweb="checkbox"] [aria-checked="true"] > span:first-of-type,
[data-testid="stSidebar"] [data-baseweb="checkbox"] input:checked + span, [data-testid="stSidebar"] [data-baseweb="checkbox"] input:checked + div{
  background-color:var(--daun) !important; border-color:var(--daun) !important; }
[data-testid="stSidebar"] [data-baseweb="checkbox"] > span:first-of-type{ width:22px !important; height:22px !important; border-radius:6px !important; }
/* tanda centang putih tebal pada kotak yang aktif */
[data-testid="stSidebar"] [data-baseweb="checkbox"]:has(input:checked) > span:first-of-type{
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5'/%3E%3C/svg%3E") !important;
  background-repeat:no-repeat !important; background-position:center !important; background-size:78% !important; }
[data-testid="stSidebar"] [data-baseweb="checkbox"] > span:first-of-type svg{ opacity:0 !important; }
/* KOTAK CENTANG BARU: kotak & ikon bawaan Streamlit disembunyikan, kotak digambar sendiri di label dan mengikuti status centang */
[data-testid="stSidebar"] [data-testid="stCheckbox"] label{ display:flex !important; align-items:center; gap:.65rem; cursor:pointer; }
[data-testid="stSidebar"] [data-testid="stCheckbox"] label > *:not(:last-child){ display:none !important; }
[data-testid="stSidebar"] [data-testid="stCheckbox"] label::before{
  content:""; flex:none; width:22px; height:22px; box-sizing:border-box;
  border:2px solid #0B140F; border-radius:6px; background:#fff center / 78% no-repeat; }
[data-testid="stSidebar"] [data-testid="stCheckbox"] label:has(input:checked)::before{
  background-color:var(--daun); border-color:var(--daun);
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5'/%3E%3C/svg%3E"); }
/* PILIHAN ALGORITMA: lingkaran bawaan disembunyikan (semua isi label yang bukan tulisan), diganti lingkaran sendiri dengan tanda centang */
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input[type="radio"]){ display:flex !important; align-items:center; gap:.65rem; cursor:pointer; }
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input[type="radio"]) *:not(p):not(p *):not(:has(p)):not([data-testid="stMarkdownContainer"]):not([data-testid="stMarkdownContainer"] *){ display:none !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input[type="radio"])::before{
  content:""; flex:none; width:22px; height:22px; box-sizing:border-box;
  border:2px solid #0B140F; border-radius:50%; background:#fff center / 70% no-repeat; }
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input[type="radio"]):has(input:checked)::before{
  background-color:var(--daun); border-color:var(--daun);
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5'/%3E%3C/svg%3E"); }
[data-testid="stSidebar"] [data-baseweb="slider"] [role="slider"]{ background:var(--daun) !important; border:2px solid #fff !important; box-shadow:0 0 0 1px var(--daun) !important; }
[data-testid="stSidebar"] [data-baseweb="select"] > div{ background:#F4F6F0 !important; border:1px solid #0B140F !important; }
/* judul bagian */
[data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3{ display:block; width:100%; margin:.4rem 0 0 !important; padding:0 0 .4rem !important;
  color:var(--kunyit) !important; font-size:.95rem !important; font-weight:700 !important; letter-spacing:.14em; text-transform:uppercase;
  border-bottom:1px solid rgba(233,168,32,.55); }
/* kotak unggah dataset & dropdown */
[data-testid="stSidebar"] [data-baseweb="select"] *, [data-testid="stSidebar"] [data-testid="stExpander"] *{
  color:#0B140F !important; -webkit-text-fill-color:#0B140F !important; }
[data-testid="stSidebar"] [data-testid="stExpander"]{ background:#fff; border:0; border-radius:10px; }
[data-testid="stSidebar"] [data-testid="stExpander"] details{ border:0 !important; }
/* kepala panel: ikon pengaturan + judul */
.side-head{ display:flex; align-items:center; gap:.8rem; margin:.2rem 0 .6rem; font-family:var(--teks); }
.side-head .ikon{ width:44px; height:44px; border-radius:12px; background:var(--kunyit); display:flex; align-items:center; justify-content:center; flex:none; }
.side-head .ikon svg{ width:24px; height:24px; stroke:#1B4535; fill:none; stroke-width:2; stroke-linecap:round; stroke-linejoin:round; }
.side-head .jdl{ font-family:var(--display); font-weight:700; font-size:1.3rem; color:#F5F7F2; line-height:1.15; }
.side-head .ket{ font-size:.85rem; color:#CFE0D3; margin-top:.2rem; }
/* grafik & tabel: kartu putih rapi agar tidak menyatu dengan foto */
[data-testid="stVegaLiteChart"], [data-testid="stArrowVegaLiteChart"], [data-testid="stDataFrame"], [data-testid="stTable"]{
  background:#fff !important; border:1px solid var(--garis); border-radius:14px; padding:.9rem .9rem .5rem; overflow:hidden; }
[data-testid="stVegaLiteChart"] text, [data-testid="stArrowVegaLiteChart"] text{ fill:#000 !important; font-weight:600; }

@media (max-width: 640px){
  .brand img, .brand .tile{ width:64px; height:64px; border-radius:16px; } .brand .nama{ font-size:1.3rem; }
  .hero{ padding:1.8rem 1.3rem; } .hero h1{ font-size:1.9rem; }
  .gizi{ gap:.15rem .9rem; } .gizi span{ border-right:0; margin:0; padding:0; }
  .hasil{ flex-wrap:wrap; } .skor{ text-align:left; min-width:100%; order:-1; display:flex; align-items:baseline; gap:.6rem; }
  .skor .bar{ flex:1; }
  .skor .teks{ flex:1; }
}
</style>
"""


def brand(logo_path=None, nama="AI FOOD", sub="Rekomendasi makanan") -> str:
    """Logo + nama aplikasi. logo_path boleh None (dipakai ikon emoji sebagai cadangan)."""
    import base64, mimetypes, os
    if logo_path and os.path.exists(logo_path):
        mime = mimetypes.guess_type(logo_path)[0] or "image/jpeg"
        data = base64.b64encode(open(logo_path, "rb").read()).decode()
        gambar = f'<img src="data:{mime};base64,{data}" alt="Logo {escape(nama)}">'
    else:
        gambar = '<div class="tile"></div>'
    return (f'<div class="brand">{gambar}<div><div class="nama">{escape(nama)}</div>'
            f'<div class="sub">{escape(sub)}</div></div></div>')


def _data_uri(path):
    import base64, mimetypes, os
    if not (path and os.path.exists(path)):
        return None
    mime = mimetypes.guess_type(path)[0] or "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()


_FOTO_CACHE = {}


def _thumbnail_uri(path: str) -> str:
    """Kecilkan foto lalu ubah ke data-URI supaya halaman tetap ringan."""
    try:
        import base64, io
        from PIL import Image
        im = Image.open(path).convert("RGB")
        im.thumbnail((240, 240))
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=85)
        return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    except Exception:
        return _data_uri(path)


def foto_kategori(kategori: str):
    """Data-URI foto kategori dari gambar/kategori/<kategori>.jpg (mis. 'Gulai & Semur' -> gulai_semur), atau None."""
    import os, re
    kunci = "kat:" + kategori
    if kunci in _FOTO_CACHE:
        return _FOTO_CACHE[kunci]
    try:
        import config
        nama_folder = getattr(config, "FOLDER_FOTO", "gambar")
    except Exception:
        nama_folder = "gambar"
    base = os.path.dirname(os.path.abspath(__file__))
    slug = re.sub(r"[^a-z0-9]+", "_", kategori.lower()).strip("_")
    ekstensi = {".jpg", ".jpeg", ".png", ".webp", ".jfif"}
    # (folder, longgar): di folder khusus kategori nama boleh 'ayam (1).png'; di folder foto umum harus persis 'ayam.*'
    calon = [(os.path.join(base, nama_folder, "kategori"), True), (os.path.join(base, "kategori"), True),
             (os.path.join(base, nama_folder), False)]
    for folder, longgar in calon:
        if not os.path.isdir(folder):
            continue
        for f in sorted(os.listdir(folder)):
            nama_f, ext = os.path.splitext(f)
            stem = re.sub(r"[^a-z0-9]+", "_", nama_f.lower()).strip("_")  # 'Ayam (1)' / 'ayam.jpg' -> 'ayam_1' / 'ayam_jpg'
            cocok = stem == slug or (longgar and stem.startswith(slug + "_")) or (not longgar and re.fullmatch(slug + r"(_\d+|_jpe?g|_png)?", stem))
            if ext.lower() in ekstensi and cocok:
                _FOTO_CACHE[kunci] = _thumbnail_uri(os.path.join(folder, f))
                return _FOTO_CACHE[kunci]
    return None


def latar_halaman(path) -> str:
    """Foto sebagai latar seluruh halaman (tetap diam saat di-scroll). Kosong jika file tidak ada."""
    uri = _data_uri(path)
    if not uri:
        return ""
    return ("<style>.stApp{background-image:linear-gradient(rgba(250,251,248,.62),rgba(250,251,248,.62)),"
            f"url({uri});background-size:cover;background-position:center;background-attachment:fixed;}}</style>")


def sidebar_head() -> str:
    return ('<div class="side-head"><div class="ikon"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg></div><div><div class="jdl">Pengaturan</div>'
            )


def hero(n_menu: int, n_kategori: int) -> str:
    """Banner awal."""
    return (
        '<div class="hero">'
        "<h1>Cari menu yang rasanya mirip dengan favoritmu</h1>"
        f"<p>Pilih satu menu atau tulis bahan dan rasa yang kamu inginkan."
        "</div>"
    )


def _chips(bahan: str, sama: set, mode: str = "sama", maks_sama: int = 8, maks_beda: int = 6) -> str:
    daftar = [b.strip() for b in str(bahan).split(",") if b.strip()]
    ya = [b for b in daftar if b in sama]
    tidak = [b for b in daftar if b not in sama]
    tampil = ya[:maks_sama] + tidak[:maks_beda]
    sisa = len(daftar) - len(tampil)
    if mode == "acuan":
        ket = f"<b>{len(daftar)}</b> bahan"
    elif mode == "sama":
        ket = f"<b>{len(ya)}</b> dari {len(daftar)} bahan sama dengan menu acuan"
    else:
        ket = f"<b>{len(ya)}</b> bahan cocok dengan pencarianmu"
    chips = "".join(f'<i class="{"sama" if x in sama else ""}">{escape(x)}</i>' for x in tampil)
    if sisa > 0:
        chips += f"<em>+{sisa} bahan lain</em>"
    return f'<div class="ketbahan">{ket}</div><div class="bahan">{chips}</div>'


def kartu(rank: int, r, skor: float, sama: set, mode: str = "sama", acuan: bool = False) -> str:
    """r = baris dataframe menu; skor 0..1; sama = himpunan bahan yang sama dengan acuan."""
    persen = int(round(max(min(skor, 1.0), 0.0) * 100))
    lencana = f'<span class="lencana">{escape(str(r["kategori"]))}</span>'
    if acuan:
        lencana += '<span class="lencana pilihan">Menu pilihanmu</span>'
    if str(r.get("vegetarian", "")).lower() == "ya":
        lencana += '<span class="lencana veg">Vegetarian</span>'
    gizi = f'<span><b>{int(r["kalori"])}</b> kkal</span>'
    for kol, nama in [("protein", "protein"), ("lemak", "lemak"), ("karbohidrat", "karbohidrat")]:
        if kol in r and r[kol] == r[kol]:
            gizi += f'<span><b>{r[kol]:g}</b> g {nama}</span>'
    if "waktu_masak" in r and r["waktu_masak"] == r["waktu_masak"]:
        gizi += f'<span><b>{int(r["waktu_masak"])}</b> menit</span>'
    alergi = [a for a in str(r.get("alergi", "-")).split(";") if a.strip() not in ("", "-")]
    catatan = f'<div class="catatan">Mengandung <b>{escape(", ".join(alergi))}</b></div>' if alergi else ""
    if acuan:  # menu pilihan: tanpa persen kemiripan
        skor_html = ""
        rank, mode, sama = "★", "acuan", set()
    else:
        skor_html = (
            '<div class="skor">'
            '<div class="teks">'
            f'<div class="angka">{persen}%</div><div class="label">kemiripan</div>'
            f'<div class="bar"><div style="width:{persen}%"></div></div>'
            "</div></div>"
        )
    return (
        f'<div class="hasil{" acuan" if acuan else ""}">'
        f'<div class="urut">{rank}</div>'
        '<div class="isi">'
        f'<div class="judul"><h3>{escape(str(r["nama"]))}</h3>{lencana}</div>'
        f'<div class="gizi">{gizi}</div>'
        f"{_chips(r['bahan'], sama, mode)}{catatan}"
        "</div>"
        f"{skor_html}"
        "</div>"
    )


def petunjuk(judul: str, isi: str, kategori: str = None) -> str:
    """Kotak info. Kalau `kategori` diberikan dan fotonya ada di gambar/kategori/, foto tampil di sisi kanan."""
    foto = foto_kategori(kategori) if kategori else None
    if not foto:
        return f'<div class="petunjuk"><b>{escape(judul)}</b><br>{escape(isi)}</div>'
    return (f'<div class="petunjuk berfoto"><div><b>{escape(judul)}</b><br>{escape(isi)}</div>'
            f'<div class="foto-kat" role="img" aria-label="{escape(kategori)}" style="background-image:url({foto})"></div></div>')
