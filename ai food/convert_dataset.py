"""
Preprocessing dataset: JSON resep Mendeley -> data/makanan.csv
Sumber: Purwanto, Wibawa & Devi (2026), Mendeley Data, DOI 10.17632/8b4ztns76h

Langkah:
 1. Buang non-makanan (sambal/saus/bumbu pelengkap, minuman) dan resep tidak layak.
 2. Normalisasi nama bahan (sinonim, singkatan, merek, kata olahan).
 3. Label kategori dari JUDUL saja (judul tidak dipakai sebagai fitur model,
    jadi label evaluasi tidak bocor ke fitur). Judul tak terklasifikasi dibuang.
 4. Turunkan cita_rasa, vegetarian, alergi dari bahan yang sudah bersih.
Jalankan: python convert_dataset.py
"""
import json, re, sys
import pandas as pd

SRC = "data_updated_sampai_1400_with_betakaroten.json"
OUT = "data/makanan.csv"
MIN_BAHAN, KAL_MIN, KAL_MAX, MIN_COVER = 3, 30, 1500, 0.6

# ------------------------------------------------------------------ bahan
MEREK = {"rose","brand","indofood","bango","abc","sasa","ladaku","desaku","sajiku","kara","bimoli",
         "filma","tropical","sania","fortune","blue","band","kokita","nutrijell","swallow","tiga",
         "kapal","api","marjan","skm","frisian","flag","indomilk","maggi","knorr","totole","sunlight"}
OLAHAN = {"iris","diiris","geprek","digeprek","halus","dihaluskan","cincang","sangrai","bubuk","potong",
          "dipotong","rebus","goreng","segar","matang","mentah","kupas","parut","giling","suwir","kukus",
          "bakar","besar","kecil","sedang","secukupnya","sesuai","selera","uk","ukuran","buah","butir",
          "siung","batang","lembar","ruas","ikat","bungkus","sdm","sdt","gr","gram","ml","kg","ekor",
          "biji","bagian","fillet","fillet","kampung","negeri","instan","kental","cair","untuk","dan",
          "atau","secukup","sachet","sacet","kaleng","botol","bks","pcs","buat","taburan","pelengkap",
          "utuh","bersih","dicincang","ditumbuk","tumbuk","ulek","uleg","muda","tua","layu","kering"}
BUANG = {"air","garam","minyak","penyedap","micin","msg","vetsin","masako","royco","kaldu","es","lidi",
         "tusuk","gigi","plastik","kertas","alumunium","foil","batu","kayu","bumbu","halus","tambahan",
         "pewarna","vanili","vanila","baking","soda","sdm","sdt","hiasan","topping","koya"}
SINONIM = [  # (pola regex pada string, nama baku) - dicek berurutan
    (r"kaldu|penyedap|royco|masako|micin|vetsin|\\bmsg\\b|bumbu (halus|instan|dasar|racik)|bahan aromatik|pemasak|^air\\b(?! asam)|minyak|^garam", ""),
    (r"\b(bamer)\b|bawang merah", "bawang merah"), (r"\b(baput)\b|bawang putih", "bawang putih"),
    (r"bombay|bombai", "bawang bombay"), (r"daun bawang|bawang daun|\bprei\b", "daun bawang"),
    (r"rawit|cengek|\bcabe\s*rawit", "cabai rawit"),
    (r"(cabe|cabai|cabay|lombok|cabs).*(hijau|ijo)|(hijau|ijo).*(cabe|cabai|lombok)", "cabai hijau"),
    (r"\bcabe\b|\bcabai\b|\bcabay\b|lombok|\bcabek\b", "cabai merah"),
    (r"\b(sereh|sere|serai)\b", "serai"), (r"\b(laos|lengkuas)\b", "lengkuas"),
    (r"\b(kunir|kunyit)\b", "kunyit"), (r"\b(jinten|jintan)\b", "jintan"), (r"\b(merica|lada|ladaku)\b", "merica"),
    (r"\b(pete|petai)\b", "petai"), (r"\b(toge|tauge|taoge)\b", "tauge"), (r"\b(baso|bakso)\b", "bakso"),
    (r"\b(telor|telur|hintalu|putih telur|kuning telur)\b", "telur"),
    (r"daun jeruk", "daun jeruk"), (r"jeruk nipis|jeruk limau|\bjeruk\b", "jeruk nipis"),
    (r"gula (merah|jawa|aren|kelapa)|\bgula aren\b|gula jawa", "gula merah"), (r"\bgula\b", "gula"),
    (r"saus tiram|saos tiram", "saus tiram"), (r"saus tomat|saos tomat|\bsaos\b|\bsaus\b", "saus tomat"),
    (r"kecap asin", "kecap asin"), (r"kecap", "kecap manis"),
    (r"asam kandis", "asam kandis"), (r"asam jawa|\basam\b|\basem\b", "asam jawa"),
    (r"santan", "santan"), (r"\b(kol|kubis)\b", "kubis"), (r"\b(timun|mentimun)\b", "timun"),
    (r"seledri", "seledri"), (r"kemangi", "kemangi"),
    (r"tepung terigu|\bterigu\b", "tepung terigu"), (r"tapioka|\bkanji\b|\baci\b", "tepung tapioka"),
    (r"kacang tanah|kacang kulit", "kacang tanah"), (r"kacang mete|kacang almond", "kacang mete"),
    (r"daging sapi|\bsapi\b|has dalam|sengkel", "daging sapi"),
    (r"\bayam\b(?! muda)|dada ayam|paha ayam|sayap ayam|daging ayam|ceker", "ayam"),
    (r"ati ampela|ampela|rempela|\bati\b|hati ayam", "ati ampela"),
    (r"\bdaun salam\b|\bsalam\b", "daun salam"), (r"\bkelapa\b", "kelapa"),
    (r"\bbawang\b", "bawang merah"),
    (r"^tomat", "tomat"), (r"^tahu", "tahu"), (r"^tempe", "tempe"), (r"^kentang", "kentang"), (r"^wortel", "wortel"),
    (r"b?e?limbing wuluh|blimbing", "belimbing wuluh"), (r"^jamur", "jamur"), (r"^beras|^nasi\b", "beras"),
]
def norm_bahan(s):
    s = re.sub(r"\(.*?\)", " ", str(s).lower())
    s = re.sub(r"[^a-z\s]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    for pat, baku in SINONIM:
        if re.search(pat, s):
            return baku
    w = [t for t in s.split() if t not in MEREK and t not in OLAHAN]
    if not w or any(t in BUANG for t in w[:1]) or w[0] in BUANG:
        return ""
    s = " ".join(w)
    return s if len(s) >= 3 and s not in BUANG else ""

# ------------------------------------------------------------------ judul
def _berat(c):
    try: return float(c.get("weight_in_grams") or 0)
    except (TypeError, ValueError): return 0.0

def cakupan_gizi(comp):
    """Porsi BERAT bahan (selain air) yang nilai gizinya ditemukan di tabel TKPI."""
    tot = ada = 0.0
    for c in comp:
        if re.search(r"\bair\b", str(c.get("ingredient", "")).lower()):
            continue
        w = _berat(c); tot += w
        if c.get("name_of_material"): ada += w
    return ada / tot if tot else 0.0

# kata/frasa "gaul", nama akun, atau keterangan non-nama-masakan yang dibuang dari judul
NOISE = [
    r"endes+", r"mommylicious", r"ugrdkitchen", r"bundanyakembar", r"imaimey", r"maknyus+", r"mama akbar ais", r"akbar ais",
    r"beserta video", r"anak kos", r"anakku", r"anak-anak", r"kanak- kanak", r"child friendly", r"cemilan anak", r"\bemak\b", r"\bmama\b",
    r"\bsuper\b", r"seadanya", r"sehari-hari", r"\bide\b", r"sat ?set", r"\bseger\b", r"\bsimple\b", r"\bsimpel\b", r"teflon",
    r"magic ?com", r"rice cooker", r"\blevel\b", r"ala2", r"nikmat makan sampai nambah", r"mudah banget untuk pemula", r"\bpraktis\b",
    r"anti ribet", r"\bkreatif\b", r"rumah rasa", r"\bversi\b", r"inspirasi bekal suami", r"edisi (rindu|kangen) ibu",
    r"kearifan lokal", r"\baku\b", r"jojga", r"lezat dan sehat", r"\bsehat\b", r"stock frozen food", r"meal prep", r"\bdiet\b",
    r"menu (lebaran|idul adha)", r"\blebaran\b", r"\bnusantara\b", r"\bhomemade\b", r"home made", r"\bspesial\b", r"\bfavorit\b",
    r"\buntuk\b", r"\bdengan\b", r"\bmudah\b", r"\bnikmat\b", r"\bkomplit\b", r"\bterenak\b", r"\bmantap\b", r"\blohu?a\b", r"\blohoa\b",
    r"\bsederhana\b", r"\bss\b", r"\balias\b.*$", r"\bedisi\b", r"\bresep\b", r"\bala\b", r"\bkhas\b", r"\bmasakan\b", r"\brumahan\b", r"\bkeluarga\b", r"\benak\b", r"\bmpasi\b",
]
# judul yang dibuang karena tidak wajar / bukan masakan Indonesia / terlalu aneh
ANEH = r"ratatouille|mapo|doufu|bulgogi|tagliatelle|perancis|prancis|isian|model tanpa|schotel|kearifan|spesialis|\bpre\b|\bfrozen\b"

def judul_bersih(t):
    t = str(t)
    t = re.split(r"\s*/\s*", t)[0]                          # "A / B" -> "A"
    t = re.sub(r"^\s*\d+\s*[\)\.\-:]?\s+", "", t)           # nomor di depan: "21 Semur" / "806) Sambal"
    t = re.sub(r"\(.*?\)|#\w+|[^\w\s'-]", " ", t)
    t = re.sub(r"\s+[-–]\s+.*$", "", t)                      # buang bagian setelah " - "
    t = re.sub(r"[\s\u00a0]+", " ", t)
    for p in NOISE:
        t = re.sub(p.replace(" ", r"\s+"), " ", t, flags=re.I)
    t = re.sub(r"\b(\w+)(\s+\1\b){2,}", r"\1", t, flags=re.I)  # 3x atau lebih: "Jawa Jawa Jawa" -> "Jawa"
    t = re.sub(r"\s+", " ", t).strip(" -,/")
    t = re.sub(r"\s+(rumah|bumbu|alias|atau)$", "", t, flags=re.I)  # sisa kata menggantung di akhir
    t = re.sub(r"^(rumah|alias)\s+", "", t, flags=re.I)
    t = re.sub(r"\b(rica|gado|asem|empek)[ ]\1\b", r"\1-\1", t, flags=re.I)   # seragamkan: Rica-Rica, Gado-Gado
    return t.title()

def judul_aneh(t):
    w = t.lower().split()
    w2 = [x for i, x in enumerate(w) if i == 0 or x != w[i - 1]]   # abaikan ulang berurutan ("Rica Rica")
    return (len(w) > 6 or len(set(w2)) < len(w2) or re.search(ANEH, t.lower()) is not None
            or bool(re.search(r"\d", t)) or bool(re.search(r"(\w)\1{3,}", t.lower())) or len(t) < 3)

# dibuang HANYA bila judul DIAWALI kata ini (bukan hidangan utama: sambal, saus, minuman, bumbu dasar)
NON_MAKANAN = r"^(sambal|sambel|cuko|cuka|saus|saos|selai|bumbu|chili oil|base|bandrek|wedang|es|jus|teh|kopi|sirup|minuman|kuah|menu|tips|dressing|kerupuk|krupuk|kaldu)\b(?! goreng)"

KATEGORI = [  # urutan = prioritas (jenis hidangan > bahan utama)
    ("Sate",   [r"\bsate\b", r"\bsatay\b", r"\btusuk\b", r"\bsempol\b"]),
    ("Mie",    [r"\bmie\b", r"\bmi\b", r"\bbihun\b", r"\bkwetiau\b", r"\bsoun\b", r"spaghetti", r"makaroni", r"lomie", r"\bbakmi\b"]),
    ("Sup",    [r"\bsoto\b", r"\bsop\b", r"\bsup\b", r"rawon", r"\bbakso\b", r"\bbaso\b", r"sayur asem", r"asem-asem", r"lodeh", r"\bbening\b",
                r"\bcap cay\b", r"capcay", r"\bkuah\b", r"coto", r"konro", r"pindang", r"gangan", r"sayur bobor", r"tekwan", r"laksan", r"celimpungan", r"\bsengsu\b"]),
    ("Gulai & Semur", [r"\bgulai\b", r"\bkari\b", r"\bopor\b", r"\bsemur\b", r"brongkos", r"tongseng", r"garang asem", r"\bgudeg\b", r"masak habang", r"\bkalio\b", r"\bkaresek\b", r"\blaksa\b", r"\bmasak karih\b", r"\bmasak\b.*\b(santan|kuning|merah)\b"]),
    ("Nasi",   [r"\bnasi\b", r"\bbubur\b", r"lontong", r"ketupat", r"lemper", r"liwet", r"tumpeng", r"\btim\b", r"arem-arem", r"\bkebuli\b", r"\bbiryani\b", r"\bkapau\b", r"\bnasi\b"]),
    ("Dessert",[r"\bkue\b", r"puding", r"pudding", r"\bbolu\b", r"brownies", r"\bcake\b", r"kolak", r"dadar gulung", r"klepon", r"donat", r"\broti\b", r"cookies", r"bingka", r"wajik", r"dodol", r"cendol", r"\blapis\b", r"\btalam\b", r"\bonde\b", r"serabi", r"martabak manis", r"pancake", r"mochi", r"nagasari", r"getuk", r"cenil", r"\bagar\b", r"\bjelly\b", r"lupis", r"pisang coklat", r"sus ", r"\bsemprit\b", r"\bpastel\b", r"risol", r"\bsawut\b", r"\bgemblong\b", r"\bkaram\b"]),
    ("Seafood",[r"pempek", r"empek", r"otak-otak", r"otak2", r"fishroll", r"\bikan\b", r"udang", r"cumi", r"kepiting", r"kerang", r"\blele\b", r"\bnila\b", r"\btuna\b", r"bandeng", r"tongkol", r"\bteri\b", r"gurame", r"gurami", r"salmon", r"bilis", r"patin", r"kakap", r"tenggiri", r"\bharuan\b", r"mujair", r"\bbaung\b", r"seafood", r"\bkembung\b", r"\bpeda\b", r"\bbelut\b", r"\bgabus\b", r"\bsepat\b", r"\bkod\b", r"rajungan", r"\bbawal\b", r"\bsarden\b", r"\bsale\b", r"\bkepala\b.*\bikan\b", r"tiram", r"\bbaronang\b", r"\bselar\b", r"\bkuwe\b", r"\bgabus\b", r"\bpepes\b.*\b(ikan|udang)\b"]),
    ("Ayam",   [r"\bayam\b", r"bebek", r"\bpenyet\b.*\bayam\b", r"\bkalkun\b", r"\bati ampela\b", r"\bampela\b", r"\bnugget\b", r"\bpuyuh\b", r"\bkepala ayam\b", r"\bceker\b"]),
    ("Daging", [r"\bsapi\b", r"daging", r"rendang", r"kambing", r"\biga\b", r"tunjang", r"babat", r"\busus\b", r"\bhati\b", r"kikil", r"dendeng", r"empal", r"\bbalungan\b", r"\bsengkel\b", r"\bcincang\b", r"\bsosis\b", r"\bkornet\b", r"\bburger\b", r"\bgepuk\b", r"abon", r"\bparu\b", r"\bcecek\b", r"\bkepala sapi\b", r"\bsengkel\b", r"\bsingkong\b.*\bdaging\b", r"\bbistik\b", r"\bsemur daging\b", r"bumbu rujak.*daging"]),
    ("Telur",  [r"telur", r"telor", r"hintalu", r"\bomelet\b", r"\bomlet\b", r"\bdadar\b", r"\bceplok\b", r"\bscrambled\b"]),
    ("Tahu & Tempe", [r"\btahu\b", r"\btempe\b", r"\btempeh\b", r"\boncom\b", r"\bmendoan\b", r"\bkering tempe\b", r"\btaoco\b", r"\bpeyek\b.*\btempe\b", r"\bbacem\b"]),
    ("Sayur",  [r"\bsayur\b", r"\btumis\b", r"kangkung", r"bayam", r"\burap\b", r"\bpecel\b", r"gado", r"lalap", r"\bcah\b", r"oseng", r"terong", r"\blabu\b", r"buncis", r"nangka", r"jantung pisang", r"\bkering kentang\b", r"kentang", r"jamur", r"\bkacang panjang\b", r"\bkecambah\b", r"\btauge\b", r"\bkol\b", r"\bkubis\b", r"\bsawi\b", r"\bwortel\b", r"\bpare\b", r"\bpepaya\b", r"\bjengkol\b", r"\bpete\b", r"\bpetai\b", r"\bleunca\b", r"\blalapan\b", r"\bbrokoli\b", r"\bkeripik\b", r"ketoprak", r"karedok", r"\brujak\b", r"\bkrecek\b", r"\bgori\b", r"\bsingkong\b", r"\bsingkong\b", r"\btalas\b", r"\bkerupuk\b", r"\bplecing\b", r"\bgudangan\b", r"\bbotok\b", r"\blabu siam\b", r"\bkapri\b", r"\bsawi\b", r"\bkeladi\b", r"\bsukun\b", r"\bgembili\b", r"\bkelor\b", r"\bkatuk\b", r"\bkemangi\b", r"\bsirsak\b", r"\bsemangka\b", r"\bsalad\b", r"\bsalada\b", r"\blodeh\b"]),
    ("Camilan",[r"\bgoreng\b", r"bakwan", r"bala-bala", r"perkedel", r"kroket", r"\bpisang\b", r"cireng", r"combro", r"misro", r"\bcemilan\b", r"\bcamilan\b", r"\bpisang\b", r"\bpanada\b", r"\bcomro\b", r"\bgehu\b", r"\bsemprong\b", r"\bgethuk\b", r"\bkue\b", r"\bkeripik\b", r"\bpastel\b", r"\bbatagor\b", r"\bsiomay\b", r"\bdimsum\b", r"\bsiomai\b", r"\bkeju\b", r"\blumpia\b", r"\bgyoza\b", r"\bpentol\b", r"\bgorengan\b"]),
]
KATEGORI_DIBUANG = {"Camilan"}   # kategori yang tidak dipakai di aplikasi
def cek(patterns, j): return any(re.search(p, j) for p in patterns)
def kategori(judul):
    j = judul.lower()
    for k, pats in KATEGORI:
        if cek(pats, j): return k
    return None

# ------------------------------------------------------------------ turunan bahan
DAGING = {"ayam","daging sapi","ikan","udang","cumi","kepiting","kerang","bebek","lele","nila","tuna","bandeng",
          "tongkol","teri","gurame","salmon","bilis","sosis","bakso","nugget","kornet","ati ampela","usus","babat",
          "iga","kikil","ebi","terasi","saus tiram","rebon","kambing","tenggiri","patin","kakap","dendeng","abon","ceker","paru","pindang","jeroan","limpa","otak","tulang","lidah","tetelan","kepala","kulit","cumi","baung","kembung","belut","gabus","sarden","pempek"}
def punya(daftar, kata): return any(re.search(rf"\b{k}\b", b) for b in daftar for k in kata)
ALERGEN = {
    "kacang": ["kacang tanah", "kacang mete", "kacang almond", "selai kacang"],
    "susu": ["susu", "keju", "mentega", "butter", "krimer", "yogurt", "skm", "whipping"],
    "telur": ["telur"], "udang": ["udang", "ebi", "terasi", "rebon", "kepiting", "rajungan"],
    "ikan": ["ikan","teri","tuna","bilis","salmon","kakap","lele","nila","tongkol","bandeng","gurame","patin","tenggiri"],
    "kedelai": ["tahu", "tempe", "kecap manis", "kecap asin", "tauco", "kedelai", "oncom"],
    "gluten": ["tepung terigu", "mie", "mi", "roti", "bihun", "spaghetti", "makaroni", "bakso"],
    "kerang": ["cumi", "kerang", "tiram", "saus tiram"],
}
RASA = [
    ("pedas", ["cabai rawit", "cabai merah", "cabai hijau", "merica", "jahe", "mustard"]),
    ("manis", ["gula", "gula merah", "kecap manis", "madu", "coklat", "cokelat", "susu kental"]),
    ("asam",  ["asam jawa", "asam kandis", "jeruk nipis", "belimbing wuluh", "cuka", "tomat", "mangga"]),
    ("gurih", ["santan", "terasi", "ebi", "kemiri", "keju", "mentega", "kacang tanah", "saus tiram", "kecap asin"]),
    ("segar", ["mint", "kemangi", "timun", "belimbing wuluh", "daun jeruk"]),
]

def main():
    raw = json.load(open(SRC))["data"]
    log = dict(awal=len(raw), nama_aneh=0, non_makanan=0, bahan_sedikit=0, tak_lengkap=0, outlier=0, tanpa_kategori=0)
    rows = []
    for r in raw:
        judul = judul_bersih(r["title"])
        if judul_aneh(judul):
            log["nama_aneh"] += 1; continue
        if not judul or re.search(NON_MAKANAN, judul.lower()):
            log["non_makanan"] += 1; continue
        comp = r.get("composition") or []
        bahan = sorted({b for b in (norm_bahan(c.get("ingredient", "")) for c in comp) if b})
        if len(bahan) < MIN_BAHAN:
            log["bahan_sedikit"] += 1; continue
        cover = cakupan_gizi(comp)
        if not r.get("total_calories") or cover < MIN_COVER:
            log["tak_lengkap"] += 1; continue
        try: porsi = max(float(re.sub(r"[^\d.]", "", str(r.get("portion"))) or 1), 1)
        except ValueError: porsi = 1
        kal = r["total_calories"] / porsi
        if not (KAL_MIN <= kal <= KAL_MAX):
            log["outlier"] += 1; continue
        kat = kategori(judul)
        if kat is None:
            log["tanpa_kategori"] += 1; continue
        rasa = [n for n, kws in RASA if punya(bahan, kws)] or ["gurih"]
        if kat == "Dessert": rasa = ["manis"] + [x for x in rasa if x != "manis"]
        rows.append(dict(
            nama=judul, kategori=kat, bahan=", ".join(bahan), cita_rasa=" ".join(rasa[:3]),
            kalori=round(kal), protein=round(r["total_protein"]/porsi, 1), lemak=round(r["total_fat"]/porsi, 1),
            karbohidrat=round(r["total_carbohydrate"]/porsi, 1),
            vegetarian="tidak" if punya(bahan, DAGING) else "ya",
            alergi=";".join(a for a, kws in ALERGEN.items() if punya(bahan, kws)) or "-",
            waktu_masak=r.get("time_to_cook"), jumlah_bahan=len(bahan)))
    df = pd.DataFrame(rows)
    df = df.sort_values("jumlah_bahan", ascending=False).drop_duplicates("nama").sort_index().reset_index(drop=True)
    df = df.drop(columns="jumlah_bahan")
    df = df[~df["kategori"].isin(KATEGORI_DIBUANG)].reset_index(drop=True)   # dibuang setelah dedup agar menu lain tidak berubah
    df.to_csv(OUT, index=False)
    print("RINGKASAN PEMBERSIHAN:", log, "-> akhir:", len(df))
    print(df.kategori.value_counts().to_string())
    return df

if __name__ == "__main__":
    main()
