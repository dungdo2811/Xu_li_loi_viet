"""Đường dẫn, ngưỡng và tham số dùng chung cho toàn dự án."""

from pathlib import Path

# Thư mục gốc của dự án (tính tương đối từ file config.py)
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data_set"
RESOURCES_DIR = BASE_DIR / "resources"

# 1. Dữ liệu dùng chung (VSEC)
CHUNG_DIR = DATA_DIR / "chung"
VSEC_PARQUET_PATH = CHUNG_DIR / "train-00000-of-00001.parquet"

# 2. Dữ liệu Tầng 1 (Từ điển âm tiết & từ vựng)
TANG1_DATA_DIR = DATA_DIR / "tang1"
VIET74K_PATH = TANG1_DATA_DIR / "Viet74K.txt"
COMMON_SYLLABLES_7K_PATH = TANG1_DATA_DIR / "common_syllables_7k.txt"
VIETNAMESE_SYLLABLES_PATH = TANG1_DATA_DIR / "vietnamese_syllables.txt"

# 3. Dữ liệu Tầng 2 (Ngữ liệu báo chí sạch & Word2Vec)
TANG2_DATA_DIR = DATA_DIR / "tang2"
VNTC_NEWS_CSV_PATH = TANG2_DATA_DIR / "vntc_news.csv"
WIKI_VI_MINI_PARQUET_PATH = TANG2_DATA_DIR / "wiki_vi_mini.parquet"
WORD2VEC_SYLLABLES_PATH = TANG2_DATA_DIR / "word2vec_vi_syllables.kv"
POLYGLOT_W2V_PKL_PATH = TANG2_DATA_DIR / "polyglot_w2v_vi.pkl"
