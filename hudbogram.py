import numpy as np
import sounddevice as sd

# Nastavení parametrů zvuku
sample_rate = 44100  # Vzorkovací frekvence (Hz)
duration = 0.1       # Délka jednoho tónu (sekundy)

def generate_tone(frequency, duration, sample_rate):
    """Vygeneruje sinusový tón s danou frekvencí a délkou."""
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    return 0.5 * np.sin(2 * np.pi * frequency * t)

# Přečtení pythonového souboru
with open('kalkulačka.py', 'r') as file:
    code = file.read()

# Mapování znaků na frekvence
audio = []
for char in code:
    # Přeskočení mezer nebo nových řádků (volitelné)
    if char == ' ' or char == '\n':
        audio.extend([0] * int(sample_rate * duration))  # Ticho pro mezery
        continue
    
    # Převod znaku na frekvenci (např. ASCII hodnota * 10)
    freq = ord(char) * 10  # Frekvence je založena na ASCII hodnotě znaku
    if freq < 100 or freq > 2000:  # Omezení frekvence na slyšitelný rozsah
        freq = 440  # Výchozí tón (A4) pro neplatné frekvence
    
    # Generování tónu pro znak
    tone = generate_tone(freq, duration, sample_rate)
    audio.extend(tone)

# Převod na numpy pole a normalizace
audio = np.array(audio)
audio = audio / np.max(np.abs(audio))  # Normalizace hlasitosti

# Přehrání zvuku
sd.play(audio, sample_rate)
sd.wait()  # Počkej, dokud se zvuk nepřehraje