import subprocess
import os
import soundfile as sf
import sounddevice as sd
from .config import PIPER_PATH, MODEL_EN, MODEL_ID

class PiperSpeaker:
    def __init__(self):
        # Cek file
        if not os.path.exists(MODEL_ID):
            print(f"⚠️ PERINGATAN: Model Indo tidak ketemu di {MODEL_ID}")

    def speak(self, text, lang_code='en'):
        if not text:
            return

        # PILIH MODEL BERDASARKAN BAHASA
        # Jika terdeteksi 'id' (Indonesian), pakai MODEL_ID
        if lang_code == 'id':
            selected_model = MODEL_ID
        else:
            selected_model = MODEL_EN # Default Inggris

        output_file = "temp_audio.wav"
        if os.path.exists(output_file):
            os.remove(output_file)

        command = [
            PIPER_PATH,
            "--model", selected_model,
            "--output_file", output_file
        ]

        try:
            # Jalankan Piper
            subprocess.run(command, input=text.encode('utf-8'), capture_output=True)

            if os.path.exists(output_file):
                data, fs = sf.read(output_file)
                sd.play(data, fs)
                sd.wait()
        except Exception as e:
            print(f"❌ Error Audio: {e}")