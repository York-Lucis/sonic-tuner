import argparse
import numpy as np
from pydub import AudioSegment
from pydub.playback import play

# Tuning systems with their base frequencies

# Equal Temperament (A4 = 432Hz)
note_freqs_432 = {
    'A': 432.00,
    'B': 486.88,
    'C': 256.87,
    'D': 288.33,
    'E': 323.63,
    'F': 343.42,
    'G': 385.37
}

# Equal Temperament (A4 = 440Hz)
note_freqs_440 = {
    'A': 440.00,
    'B': 493.88,
    'C': 261.63,
    'D': 293.66,
    'E': 329.63,
    'F': 349.23,
    'G': 392.00
}

# Pythagorean Tuning (Example in C Major Scale)
note_freqs_pythagorean = {
    'C': 256.00,
    'D': 288.00,
    'E': 324.00,
    'F': 341.33,
    'G': 384.00,
    'A': 432.00,
    'B': 486.00
}

# Just Intonation (Example in C Major Scale)
note_freqs_just = {
    'C': 256.00,
    'D': 288.00,
    'E': 320.00,
    'F': 341.33,
    'G': 384.00,
    'A': 426.67,
    'B': 480.00
}

# Meantone Temperament (Example in C Major Scale)
note_freqs_meantone = {
    'C': 261.63,
    'D': 293.66,
    'E': 327.03,
    'F': 349.23,
    'G': 391.55,
    'A': 430.54,
    'B': 489.54
}

# Harmonic Series (Example starting at A4 = 440Hz)
note_freqs_harmonic = {
    'A': 440.00,
    'E': 660.00,   # Perfect fifth (3rd harmonic)
    'D': 586.67,   # Perfect fourth (4th harmonic)
    'C#': 550.00,  # Major third (5th harmonic)
    'C': 528.00,   # Minor third (6th harmonic)
    'G#': 733.33,  # Major sixth (8th harmonic)
    'F#': 704.00   # Minor sixth (10th harmonic)
}

# Golden Ratio (Phi)
note_freqs_golden = {
    'A': 440.00,
    'C#': 711.92,  # Applying golden ratio to 440Hz
    'E': 1149.63,  # Further applying golden ratio
    'G#': 1853.14,
    'C#': 2994.77,
    'F#': 4847.91
}

# Solfeggio Frequencies
note_freqs_solfeggio = {
    'Ut': 396.00,
    'Re': 417.00,
    'Mi': 528.00,
    'Fa': 639.00,
    'Sol': 741.00,
    'La': 852.00
}

# Planetary Tunings (Cosmic Octave)
note_freqs_cosmic = {
    'Earth Day': 136.10,   # C# in this system
    'Earth Year': 32.74,   # C# an octave lower
    'Sun': 126.22,         # G in this system
    'Moon': 210.42,        # G# in this system
    'Mercury': 141.27,     # C# in this system
    'Venus': 221.23        # A in this system
}

def generate_sine_wave(frequency, duration=1, base_freq=440):
    """Generate a sine wave of a given frequency (Hz) and duration (seconds)."""
    # Adjust sample rate according to base frequency
    standard_sample_rate = 44100  # Standard sample rate
    sample_rate = int(standard_sample_rate * (base_freq / 440))  # Adjusted sample rate

    # Generate time values
    t = np.linspace(0, duration, int(sample_rate * duration), False)

    # Generate sine wave
    wave = 0.5 * np.sin(2 * np.pi * frequency * t)
    wave = (wave * 32767).astype(np.int16)

    # Convert to audio segment
    audio_segment = AudioSegment(wave.tobytes(), frame_rate=sample_rate, sample_width=wave.dtype.itemsize, channels=1)
    return audio_segment


def play_notes(notes, tuning, duration):
    """Play a sequence of notes using the selected tuning."""
    freqs = globals()[f'note_freqs_{tuning}']
    
    base_freq = 432
    if tuning != '432':
        base_freq = 440

    for note in notes:
        if note in freqs:
            wave = generate_sine_wave(freqs[note], duration, base_freq=base_freq)
            play(wave)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Play notes using various ancient and modern tuning systems.")

    parser.add_argument("-d", "--duration", type=int, default=1, help="Play duration of each note (seconds).")
    parser.add_argument("-n", "--notes", type=str, required=True, help="Sequence of notes to play (e.g., ADG or 'Earth Day,Sun' for cosmic tuning)")
    parser.add_argument("-t", "--tuning", type=str, 
        choices=[ '432', '440', 'harmonic', 'pythagorean', 'golden', 'solfeggio', 'cosmic', 'just', 'meantone' ],
        default='432', help="Choose the tuning system to use"
    )

    args = parser.parse_args()

    if args.tuning in ['cosmic', 'solfeggio']:
        notes = [note.strip() for note in args.notes.split(',')]
    else:
        notes = list(args.notes.upper())

    if args.duration < 1:
        print('Invalid option for note duration, going default (1 second for each note)')
        args.duration = 1

    play_notes(notes, args.tuning, args.duration)
