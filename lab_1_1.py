import numpy as np
import matplotlib.pyplot as plt
from scipy.io.wavfile import write
from scipy.signal import square, sawtooth

def tone(f, t, waveform='harmonic', fs=44100):

    n_samples = int(fs * t)
    time = np.linspace(0, t, n_samples, endpoint=False)
    
    phase = 2 * np.pi * f * time
    
    if waveform == 'harmonic':
        signal = np.sin(phase) 
    elif waveform == 'square':
        signal = square(phase)  
    elif waveform == 'triangle':
        signal = sawtooth(phase, width=0.5) 
    elif waveform == 'sawtooth':
        signal = sawtooth(phase, width=1.0)  
    
    max_amp = np.max(np.abs(signal))
    signal = signal / max_amp
    
    return signal.astype(np.float32)

fs = 44100
duration = 0.1
freq = 440

forms = ['harmonic', 'square', 'triangle', 'sawtooth']
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
axes = axes.flatten()

for ax, form in zip(axes, forms):
    sig = tone(freq, duration, waveform=form, fs=fs)
    time = np.linspace(0, duration, len(sig), endpoint=False)
    
    mask = time <= 0.005
    ax.stem(time[mask], sig[mask], linefmt='C0-', markerfmt='C0o', basefmt='k-')
    ax.set_title(f'Форма: {form}')
    ax.set_xlabel('Время (с)')
    ax.set_ylabel('Амплитуда')
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
#for form in forms:
#    sig = tone(440, 1.0, waveform=form, fs=fs) 
#    write(f'D:/цос/tone_{form}.wav', fs, sig)