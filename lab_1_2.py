import numpy as np
import matplotlib.pyplot as plt
from lab_1_1 import tone
from scipy.io.wavfile import write

def musical_tone(f, t, waveform='harmonic', fs=44100, db=-30, harmonics=None):

    n_samples = int(fs * t)
    
    if harmonics is None:
        harmonics = [0.6, 0.4, 0.3, 0.2, 0.1]
    
    signal = np.zeros(n_samples)
    max_freq = 20000 
    
    for i, amp in enumerate(harmonics, start=1):
        harmonic_freq = f * i
        if harmonic_freq > max_freq:
            break
        signal += amp * tone(harmonic_freq, t, waveform, fs)
    
    max_amp = np.max(np.abs(signal))
    signal = signal / max_amp
    
    end_amp = 10 ** (db / 20.0)
    envelope = np.exp(np.linspace(0, np.log(end_amp), n_samples))
    signal *= envelope
    
    return signal.astype(np.float32)


signal = musical_tone(
    f = 440, 
    t = 2.0, 
    waveform = 'harmonic', 
    fs = 44100, 
    db = -40
)

f = 440
fs = 44100
t = 2.0
    
decay_int16 = np.int16(signal * 32767)
write("single_signal.wav", fs, decay_int16)

plt.figure(figsize=(10, 4))
t_vis_decay = np.linspace(0, t, int(t * fs), endpoint=False)
plt.plot(t_vis_decay, signal)
plt.title("Затухающий составной тон (440 Гц, -40 дБ, 2.0 с)")
plt.xlabel("Время (с)")
plt.ylabel("Амплитуда")
plt.grid(True)
plt.show()