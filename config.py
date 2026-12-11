"""
PUSAT PENGATURAN — ubah nilai di sini untuk bereksperimen.
Semua file lain (recommender.py, evaluate.py, app.py) membaca dari sini.
"""


DATA_PATH = "data/makanan.csv"


TEXT_COLS = ["bahan", "cita_rasa", "kategori"]

NUM_COLS = ["kalori", "protein", "lemak", "karbohidrat"]


METHOD = "cosine"       
KNN_METRIC = "cosine"    
USE_NUMERIC = True      
NUM_WEIGHT = 0.5        

TOP_N = 5


EVAL_K = [3, 5, 10]                    
WEIGHT_SWEEP = [0.0, 0.25, 0.5, 0.75, 1.0]  



FOLDER_FOTO = "gambar kategori"
