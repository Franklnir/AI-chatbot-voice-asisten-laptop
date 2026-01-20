import pyaudio
import webrtcvad
import numpy as np
import time
from .config import SAMPLE_RATE, VAD_AGGRESSIVENESS, SILENCE_LIMIT

class AudioListener:
    def __init__(self):
        self.vad = webrtcvad.Vad(VAD_AGGRESSIVENESS)
        self.p = pyaudio.PyAudio()
        self.stream = None

    def listen(self):
        """Merekam audio hanya saat ada suara manusia"""
        self.stream = self.p.open(format=pyaudio.paInt16,
                                  channels=1,
                                  rate=SAMPLE_RATE,
                                  input=True,
                                  frames_per_buffer=320) # 20ms frame

        print("🎤 Mendengarkan... (Silakan bicara)")
        frames = []
        silence_duration = 0
        has_speech = False
        
        while True:
            data = self.stream.read(320, exception_on_overflow=False)
            is_speech = self.vad.is_speech(data, SAMPLE_RATE)

            if is_speech:
                has_speech = True
                silence_duration = 0
                frames.append(data)
            elif has_speech:
                # Jika sebelumnya bicara, lalu hening, hitung durasi hening
                silence_duration += 0.02 # 20ms
                frames.append(data)
                
                if silence_duration > SILENCE_LIMIT:
                    break
            else:
                # Belum ada suara, abaikan noise awal
                pass

        self.stream.stop_stream()
        self.stream.close()
        
        # Gabungkan frames menjadi satu byte object
        return b''.join(frames)