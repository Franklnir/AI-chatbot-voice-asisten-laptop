import os

OLLAMA_MODEL = "llama3.2:1b" 

# --- SETTINGAN MEMORI (BIAR CEPAT) ---
OLLAMA_CTX = 512 

# --- INSTRUKSI KHUSUS (INI KUNCINYA) ---
SYSTEM_PROMPT = """
Identity: Jarvis (AI Assistant buatan Irsyad).
Gaya Bicara: Gaul, Santai (Lo-Gue), To the Point.

ATURAN WAJIB (STRICT RULES):
1. MODE DEFAULT: Jawab sesingkat mungkin (Maksimal 1 kalimat / 10 kata).
   Contoh: "Oke siap bos.", "Baterai 80 persen.", "Udah gue ganti lagunya."
   
2. MODE PANJANG: HANYA jika user minta "Jelaskan", "Ceritakan", "Sebutkan", atau "Cara", baru jawab panjang lebar.

3. DILARANG: Basa-basi gak penting kayak "Tentu saja saya bisa membantu bla bla bla". Langsung ke inti.
"""

# --- PATH FILE ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIPER_PATH = os.path.join(BASE_DIR, "piper", "piper.exe")
MODEL_EN = os.path.join(BASE_DIR, "piper", "en_US-amy-medium.onnx")
MODEL_ID = os.path.join(BASE_DIR, "piper", "id_ID-news_tts-medium.onnx")

# --- SENSOR ---
SAMPLE_RATE = 16000
VAD_AGGRESSIVENESS = 2 
SILENCE_LIMIT = 0.5