import numpy as np
from scipy.io.wavfile import write
from lab_1_2 import musical_tone

note_frequencies = {
    'C4': 261.63,   'C#4': 277.18, 'Db4': 277.18,
    'D4': 293.66,   'D#4': 311.13, 'Eb4': 311.13,
    'E4': 329.63,
    'F4': 349.23,   'F#4': 369.99, 'Gb4': 369.99,
    'G4': 392.00,   'G#4': 415.30, 'Ab4': 415.30,
    'A4': 440.00,   'A#4': 466.16, 'Bb4': 466.16,
    'B4': 493.88,
    
    'C5': 523.25,   'C#5': 554.37, 'Db5': 554.37,
    'D5': 587.33,   'D#5': 622.25, 'Eb5': 622.25,
    'E5': 659.25,
    'F5': 698.46,   'F#5': 739.99, 'Gb5': 739.99,
    'G5': 783.99,   'G#5': 830.61, 'Ab5': 830.61,
    'A5': 880.00,   'A#5': 932.33, 'Bb5': 932.33,
    'B5': 987.77,
    
    'C6': 1046.50,  'C#6': 1108.73, 'Db6': 1108.73,
    'D6': 1174.66,  'D#6': 1244.51, 'Eb6': 1244.51,
    'E6': 1318.51,
    'F6': 1396.91,  'F#6': 1479.98, 'Gb6': 1479.98,
    'G6': 1567.98,  'G#6': 1661.22, 'Ab6': 1661.22,
    'A6': 1760.00,  'A#6': 1864.66, 'Bb6': 1864.66,
    'B6': 1975.53,
}

def create_song(notes, duration=0.5, waveform='harmonic', fs=44100, db=-20, harmonics=None):

    song = np.array([], dtype=np.float32)
    
    for note in notes:
        if note == 'P': 
            pause_samples = int(fs * duration)
            pause = np.zeros(pause_samples, dtype=np.float32)
            song = np.concatenate((song, pause))
        elif note in note_frequencies:
            frequency = note_frequencies[note]
            tone_signal = musical_tone(frequency, duration, waveform, fs, db, harmonics)
            song = np.concatenate((song, tone_signal))
    
    return song

melody = ['C5', 'B4', 'A4', 'G#4', 'A4', 'C5', 'P', 'D5', 'C5', 'B4', 'C5', 'E5', 'P', 
          'F5', 'E5', 'D#5', 'E5', 'B5', 'P', 'A5', 'G#5', 'A5', 'B5', 'P', 
          'A5', 'G#5', 'A5', 'B5', 'P', 'A5', 'G#5', 'A5', 'C6']

note_duration = 0.30 
sampling_rate = 44100
db = -15


song = create_song(
    melody, 
    duration = note_duration, 
    waveform = 'harmonic', 
    fs = sampling_rate, 
    db = db
)

output_filename = 'my_song.wav'
write(output_filename, sampling_rate, song)
