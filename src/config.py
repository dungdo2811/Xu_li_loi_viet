"""Đường dẫn, ngưỡng và tham số dùng chung cho toàn dự án (đọc từ file .env)."""

import os
from pathlib import Path


def load_env_file(env_path):
    """Đọc các biến từ file .env và nạp vào os.environ nếu chưa có.
    Nhận đường dẫn env_path, trả về dict chứa các cặp tên biến và giá trị."""
    loaded_vars = {}
    if not os.path.exists(env_path):
        return loaded_vars

    with open(env_path, "r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            # Bỏ qua dòng trống hoặc dòng ghi chú bắt đầu bằng dấu #
            if not clean_line or clean_line.startswith("#"):
                continue
            if "=" in clean_line:
                key, value = clean_line.split("=", 1)
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                loaded_vars[key] = value
                if key not in os.environ:
                    os.environ[key] = value
    return loaded_vars


# Thư mục gốc của dự án và nạp file .env
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"
load_env_file(ENV_PATH)

DATA_DIR = BASE_DIR / os.getenv("DATA_DIR", "data_set")
RESOURCES_DIR = BASE_DIR / os.getenv("RESOURCES_DIR", "resources")

# 1. Dữ liệu dùng chung & chia tập (VSEC)
CHUNG_DIR = DATA_DIR / "chung"
VSEC_PARQUET_PATH = DATA_DIR / os.getenv("VSEC_FILE", "chung/train-00000-of-00001.parquet")
RANDOM_SEED = int(os.getenv("RANDOM_SEED", "42"))
TRAIN_RATIO = float(os.getenv("TRAIN_RATIO", "0.8"))
VAL_RATIO = float(os.getenv("VAL_RATIO", "0.1"))
TEST_RATIO = float(os.getenv("TEST_RATIO", "0.1"))

# 2. Dữ liệu & tham số Tầng 1 (Lỗi phi từ vựng)
TANG1_DATA_DIR = DATA_DIR / "tang1"
VIET74K_PATH = DATA_DIR / os.getenv("VIET74K_FILE", "tang1/Viet74K.txt")
COMMON_SYLLABLES_7K_PATH = DATA_DIR / os.getenv("COMMON_SYLLABLES_FILE", "tang1/common_syllables_7k.txt")
VIETNAMESE_SYLLABLES_PATH = DATA_DIR / os.getenv("SYLLABLES_DICT_FILE", "tang1/vietnamese_syllables.txt")
MAX_EDIT_DISTANCE = int(os.getenv("MAX_EDIT_DISTANCE", "2"))
TOP_K_CANDIDATES = int(os.getenv("TOP_K_CANDIDATES", "5"))

# 3. Dữ liệu & tham số Tầng 2 (Lỗi ngữ cảnh N-gram & Word2Vec)
TANG2_DATA_DIR = DATA_DIR / "tang2"
VNTC_NEWS_CSV_PATH = DATA_DIR / os.getenv("VNTC_NEWS_FILE", "tang2/vntc_news.csv")
WIKI_VI_MINI_PARQUET_PATH = DATA_DIR / os.getenv("WIKI_MINI_FILE", "tang2/wiki_vi_mini.parquet")
WORD2VEC_SYLLABLES_PATH = DATA_DIR / os.getenv("WORD2VEC_SYLLABLES_FILE", "tang2/word2vec_vi_syllables.kv")
POLYGLOT_W2V_PKL_PATH = DATA_DIR / os.getenv("POLYGLOT_W2V_FILE", "tang2/polyglot_w2v_vi.pkl")
NGRAM_MODEL_PATH = RESOURCES_DIR / os.getenv("NGRAM_MODEL_FILE", "ngram_model.pkl")

NGRAM_ORDER = int(os.getenv("NGRAM_ORDER", "3"))
SMOOTHING_K = float(os.getenv("SMOOTHING_K", "1.0"))
NGRAM_THRESHOLD = float(os.getenv("NGRAM_THRESHOLD", "2.0"))
USE_WORD2VEC = os.getenv("USE_WORD2VEC", "false").lower() == "true"
WORD2VEC_WEIGHT = float(os.getenv("WORD2VEC_WEIGHT", "0.3"))

# 4. Cấu hình ứng dụng Demo Streamlit
APP_PORT = int(os.getenv("APP_PORT", "8501"))
DEBUG_MODE = os.getenv("DEBUG_MODE", "false").lower() == "true"
