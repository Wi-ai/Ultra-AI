#  pip install SpeechRecognition 
# pip install PyAudio
import speech_recognition as sr

r = sr.Recognizer()

# ✅ Reads an audio file directly
with sr.AudioFile("sample.wav") as source:
    print("Processing audio file...")
    audio = r.record(source)  # Reads the entire audio file

# Recognize the speech
try:
    text = r.recognize_google(audio)
    print("Transcription:", text)
except sr.UnknownValueError:
    print("Could not understand the audio")
except sr.RequestError as e:
    print(f"Could not request results; {e}")

import os

# Hide ALSA and JACK warning spam in terminal
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"
os.close(2)
import threading

#pip install colorma
from colorama import Fore,Style,init

init(autoreset=True)

def print_loop():
    while True:
        print(Fore.GREEN + "Listning...", end="",flush=True)
        print(Style.RESET_ALL,end="",flush=True)

def Speech_To_Text_Python():
    recognizer  = sr.Recognizer()
    recognizer.dynamic_energy_threshold = False
    recognizer.energy_threshold = 3400
    recognizer.dynamic_energy_adjustment_damping = 0.010
    recognizer.dynamic_energy_ratio = 1.0
    recognizer.pause_threshold = 0.3
    recognizer.operation_timeout = None
    recognizer.phrase_threshold = 0.2
    recognizer.non_speaking_duration = 0.2

    # Pass the path to an audio file instead of a microphone
    with sr.AudioFile("/workspaces/Ultra-AI/sample.wav") as source:
        recognizer.adjust_for_ambient_noise(source)
        while True:
            print(Fore.GREEN + "Listning...", end="",flush=True)
            try:
                audio = recognizer.listen(source, timeout=None)
                print("\r" + Fore.LIGHTBLACK_EX + "Recog...", end="",flush=True)
                recognizer_text = recognizer.recognize_google_cloud(audio).lower()
                if recognizer_text:
                    text = recognizer_text
                    print("\r" + Fore.Blue + "NetHyTech : " + text)
                    return text
                else:
                    return ""
            except sr.UnknownValueError:
                recognizer_text = "Sorry, I could not understand what you said."
            finally:
                print("\r",end="",flush=True)

            os.system('cls' if os.name == "nt" else "clear")

        stt_thread = threading.Thread(target=Speech_To_Text_Python)
        print_thread = threading.Thread(target=print_loop)
        stt_thread.start()
        print_thread.start()
        stt_thread.join()
        print_thread.join()


Speech_To_Text_Python()

