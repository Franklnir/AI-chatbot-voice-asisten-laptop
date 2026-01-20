import ollama
import re
import psutil    # Untuk Cek Baterai
import pyautogui # Untuk Kontrol Lagu/Keyboard
import random    # Untuk Acak Trik
from .config import OLLAMA_MODEL, SYSTEM_PROMPT

class AI_Brain:
    def __init__(self):
        self.system_message = {'role': 'system', 'content': SYSTEM_PROMPT}
        self.history = []
        
        # Daftar Trik Skateboard buat tantangan
        self.tricks = [
            "Coba Ollie setinggi mungkin bro!", 
            "Gas latihan Kickflip!", 
            "Pop Shuvit enak nih!", 
            "Manual seimbang mungkin.", 
            "Coba 180 (One Eighty) frontside.",
            "Heelflip, berani gak?"
        ]

    def check_system_status(self, text):
        """Fitur Cek Hardware (Baterai)"""
        if "baterai" in text or "battery" in text:
            battery = psutil.sensors_battery()
            percent = battery.percent
            status = "lagi dicas" if battery.power_plugged else "gak dicas"
            return f"Baterai laptop {percent} persen, {status}."
        return None

    def media_control(self, text):
        """Fitur DJ (Play/Pause/Next)"""
        if "lagu" in text or "music" in text:
            if "next" in text or "lanjut" in text or "ganti" in text:
                pyautogui.press('nexttrack')
                return "Lagu diganti bos."
            elif "stop" in text or "pause" in text or "jeda" in text:
                pyautogui.press('playpause')
                return "Musik dipause."
            elif "play" in text or "putar" in text or "gas" in text:
                pyautogui.press('playpause')
                return "Musik diputar."
        return None

    def skateboard_coach(self, text):
        """Fitur Tantangan Trik"""
        if "trik" in text or "trick" in text or "tantangan" in text or "challenge" in text:
            pilihan = random.choice(self.tricks)
            return f"Tantangan dari Irsyad: {pilihan}"
        return None

    def calculate_math(self, text):
        """Kalkulator Python"""
        try:
            text_clean = text.lower().replace("dikali", "*").replace("kali", "*").replace("x", "*")
            text_clean = text_clean.replace("dibagi", "/").replace("bagi", "/")
            text_clean = text_clean.replace("ditambah", "+").replace("tambah", "+")
            text_clean = text_clean.replace("dikurang", "-").replace("kurang", "-")
            match = re.search(r'(\d+)\s*([\+\-\*\/])\s*(\d+)', text_clean)
            if match:
                res = eval(match.group(0))
                return str(int(res)) if int(res) == res else str(res)
        except:
            pass
        return None

    def think(self, user_text):
        user_text = user_text.lower().strip()
        
        # --- URUTAN LOGIKA JARVIS (Cheatsheet) ---
        
        # 1. CEK IDENTITAS (LOYALITAS IRSYAD)
        if any(x in user_text for x in ["siapa yang buat", "who made you", "siapa penciptamu", "siapa irsyad"]):
            return "Gue dibuat sama Irsyad, programmer paling gokil."

        # 2. CEK DJ MODE (LAGU)
        dj_reply = self.media_control(user_text)
        if dj_reply: return dj_reply

        # 3. CEK BATERAI
        bat_reply = self.check_system_status(user_text)
        if bat_reply: return bat_reply

        # 4. CEK TRIK SKATEBOARD
        trick_reply = self.skateboard_coach(user_text)
        if trick_reply: return trick_reply

        # 5. CEK MATEMATIKA & STOP
        if user_text in ["stop", "diam", "berhenti", "shut up"]: return "Oke."
        math_res = self.calculate_math(user_text)
        if math_res: return f"Jawabannya {math_res}."

        # 6. AKHIRNYA KE AI (Untuk ngobrol bebas)
        self.history.append({'role': 'user', 'content': user_text})
        if len(self.history) > 2: self.history = self.history[-2:]

        response = ollama.chat(
            model=OLLAMA_MODEL, 
            messages=[self.system_message] + self.history,
            options={'num_ctx': 512}
        )
        
        reply = response['message']['content'].replace("<think>", "").split("</think>")[-1].strip()
        self.history.append({'role': 'assistant', 'content': reply})
        return reply