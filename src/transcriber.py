from faster_whisper import WhisperModel
import numpy as np
from .config import SAMPLE_RATE

class LocalTranscriber:
    def __init__(self):
        print("⏳ Memuat Telinga Smart-RAM (Whisper BASE)...")
        # Base model tetap pilihan terbaik untuk laptop standar.
        self.model = WhisperModel("base", device="cpu", compute_type="int8")
        print("✅ Telinga Siap (Akurasi Tinggi).")

    def enhance_audio(self, audio_data):
        # 1. Ubah ke Float32
        audio_array = np.frombuffer(audio_data, dtype=np.int16).astype(np.float32)
        
        # 2. Normalisasi standar (-1.0 s/d 1.0)
        audio_array = audio_array / 32768.0

        # 3. Smart Boost (Lebih halus dari sebelumnya)
        max_val = np.max(np.abs(audio_array))
        
        # Boost hanya jika suara terdeteksi tapi pelan
        if max_val > 0.01 and max_val < 0.7: 
            target = 0.85 
            gain = target / max_val
            audio_array = audio_array * gain
            audio_array = np.clip(audio_array, -1.0, 1.0)
            
        return audio_array

    def transcribe(self, audio_data):
        audio_array = self.enhance_audio(audio_data)

        prompt_context = (
            "Konteks: Percakapan Bahasa Indonesia sehari-hari & English. "
            "Topik: Skateboard, Irsyad (Creator), Resep Makanan, Angka (10, 20, 100), Nasi Goreng. "
            "Ejaan harus baku dan benar."
        )

        segments, info = self.model.transcribe(
            audio_array, 
            beam_size=2,       # <-- KEMBALIKAN KE 2 (Biar Gak Bodoh/Typo)
            temperature=0.0,   
            best_of=2,         # Cek 2 kemungkinan terbaik
            initial_prompt=prompt_context,
            condition_on_previous_text=False,
            vad_filter=True
        )
        
        full_text = ""
        for segment in segments:
            full_text += segment.text + " "
            
        text = full_text.strip()

        # Filter Halusinasi
        blacklist = ["Subtitles by", "Amara.org", "Thank you", "Terima kasih"]
        for bad_word in blacklist:
            if bad_word.lower() in text.lower() and len(text) < 20:
                return "", info.language

        return text, info.language