import time
import colorama
from colorama import Fore
from src.listener import AudioListener
from src.transcriber import LocalTranscriber
from src.brain import AI_Brain
from src.speaker import PiperSpeaker

def main():
    colorama.init(autoreset=True)
    print(Fore.CYAN + "=== SKATEBOARD AI: BILINGUAL MODE (FLASH) ===")

    try:
        ear = AudioListener()
        scribe = LocalTranscriber()
        brain = AI_Brain()
        mouth = PiperSpeaker()
    except Exception as e:
        print(Fore.RED + f"Init Error: {e}")
        return

    print(Fore.GREEN + "\nSiap! Bicara Indo atau Inggris...")

    while True:
        try:
            # 1. DENGAR
            audio_data = ear.listen()
            print(Fore.YELLOW + "⚡", end="", flush=True)

            # 2. TRANSKRIP (Dapat Teks + Bahasa)
            user_text, lang_code = scribe.transcribe(audio_data)
            
            if not user_text:
                continue

            # Tampilkan bahasa yang terdeteksi
            lang_icon = "🇮🇩" if lang_code == 'id' else "🇬🇧"
            print(Fore.WHITE + f"\nUser ({lang_icon}): {user_text}")

            # 3. BERPIKIR
            ai_reply = brain.think(user_text)
            print(Fore.CYAN + f"AI: {ai_reply}")

            # 4. BICARA (Kirim kode bahasa biar suaranya cocok)
            mouth.speak(ai_reply, lang_code)

        except KeyboardInterrupt:
            break
        except Exception as e:
            print(Fore.RED + f"Error: {e}")

if __name__ == "__main__":
    main()