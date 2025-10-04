# SonicTuner

A Python application for playing musical notes using various ancient and modern tuning systems, including 432Hz, Pythagorean tuning, Just Intonation, and cosmic frequencies.

## Project Description

SonicTuner is a comprehensive musical tuning application that allows users to play notes using different tuning systems from throughout history. The application supports everything from modern equal temperament to ancient Pythagorean tuning, cosmic frequencies, and Solfeggio frequencies, making it valuable for musicians, researchers, and anyone interested in alternative tuning systems.

### Key Features

- **Multiple Tuning Systems**: Support for 9 different tuning systems
- **Ancient Tuning Methods**: Pythagorean, Just Intonation, and Meantone temperaments
- **Modern Standards**: 432Hz and 440Hz equal temperament
- **Cosmic Frequencies**: Planetary and cosmic octave tunings
- **Solfeggio Frequencies**: Traditional healing frequencies
- **Golden Ratio Tuning**: Mathematical harmony based on phi
- **Harmonic Series**: Natural harmonic relationships
- **Flexible Note Input**: Support for both standard notes and cosmic frequency names
- **Customizable Duration**: Adjustable note length for each tuning system

## Installation Instructions

### Prerequisites

- Python 3.7 or higher
- Audio output device (speakers or headphones)

### Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/York-Lucis/sonic-tuner.git
   cd sonic-tuner
   ```

2. **Install dependencies**:
   ```bash
   pip install pydub numpy
   ```

### Dependencies

- `pydub` - Audio processing and playback
- `numpy` - Numerical operations for wave generation
- `argparse` - Command-line interface (built-in)

## Usage Guide

### Basic Usage

The application uses command-line arguments to specify notes, tuning system, and duration:

```bash
python main.py -n <notes> -t <tuning> -d <duration>
```

### Command Line Arguments

| Argument | Short | Description | Required |
|----------|-------|-------------|----------|
| `--notes` | `-n` | Sequence of notes to play | Yes |
| `--tuning` | `-t` | Tuning system to use | No (default: 432) |
| `--duration` | `-d` | Duration of each note in seconds | No (default: 1) |

### Supported Tuning Systems

#### 1. Equal Temperament (432Hz)
```bash
python main.py -n "C,D,E,F,G,A,B" -t "432" -d 2
```
- **Base Frequency**: A4 = 432Hz
- **Use Case**: Alternative tuning for healing and meditation
- **Notes**: Standard A, B, C, D, E, F, G

#### 2. Equal Temperament (440Hz)
```bash
python main.py -n "C,D,E,F,G,A,B" -t "440" -d 2
```
- **Base Frequency**: A4 = 440Hz
- **Use Case**: Standard modern tuning
- **Notes**: Standard A, B, C, D, E, F, G

#### 3. Pythagorean Tuning
```bash
python main.py -n "C,D,E,F,G,A,B" -t "pythagorean" -d 2
```
- **Base Frequency**: C = 256Hz
- **Use Case**: Ancient Greek tuning system
- **Notes**: Standard A, B, C, D, E, F, G

#### 4. Just Intonation
```bash
python main.py -n "C,D,E,F,G,A,B" -t "just" -d 2
```
- **Base Frequency**: C = 256Hz
- **Use Case**: Pure harmonic intervals
- **Notes**: Standard A, B, C, D, E, F, G

#### 5. Meantone Temperament
```bash
python main.py -n "C,D,E,F,G,A,B" -t "meantone" -d 2
```
- **Base Frequency**: C = 261.63Hz
- **Use Case**: Renaissance and Baroque music
- **Notes**: Standard A, B, C, D, E, F, G

#### 6. Harmonic Series
```bash
python main.py -n "A,E,D,C#,C,G#,F#" -t "harmonic" -d 2
```
- **Base Frequency**: A4 = 440Hz
- **Use Case**: Natural harmonic relationships
- **Notes**: A, E, D, C#, C, G#, F#

#### 7. Golden Ratio Tuning
```bash
python main.py -n "A,C#,E,G#,C#,F#" -t "golden" -d 2
```
- **Base Frequency**: A4 = 440Hz
- **Use Case**: Mathematical harmony based on phi (1.618)
- **Notes**: A, C#, E, G#, C#, F#

#### 8. Solfeggio Frequencies
```bash
python main.py -n "Ut,Re,Mi,Fa,Sol,La" -t "solfeggio" -d 3
```
- **Frequencies**: 396, 417, 528, 639, 741, 852 Hz
- **Use Case**: Traditional healing frequencies
- **Notes**: Ut, Re, Mi, Fa, Sol, La

#### 9. Cosmic Octave
```bash
python main.py -n "Earth Day,Sun,Moon,Mercury,Venus" -t "cosmic" -d 4
```
- **Frequencies**: Planetary and cosmic frequencies
- **Use Case**: Astrological and cosmic harmony
- **Notes**: Earth Day, Earth Year, Sun, Moon, Mercury, Venus

### Examples

#### Play a C major scale in 432Hz:
```bash
python main.py -n "C,D,E,F,G,A,B,C" -t "432" -d 1
```

#### Play healing Solfeggio frequencies:
```bash
python main.py -n "Ut,Re,Mi,Fa,Sol,La" -t "solfeggio" -d 3
```

#### Play cosmic frequencies:
```bash
python main.py -n "Earth Day,Sun,Moon" -t "cosmic" -d 5
```

#### Play a chord in Just Intonation:
```bash
python main.py -n "C,E,G" -t "just" -d 2
```

## Technical Details

### Wave Generation

The application generates pure sine waves using the formula:
```
wave = 0.5 * sin(2 * π * frequency * time)
```

### Sample Rate Adjustment

The sample rate is automatically adjusted based on the base frequency:
```
sample_rate = 44100 * (base_freq / 440)
```

### Audio Format

- **Format**: 16-bit PCM WAV
- **Channels**: Mono
- **Sample Rate**: Variable (based on tuning system)

## Tuning System Details

### Frequency Relationships

#### Pythagorean Tuning
Based on perfect fifths (3:2 ratio):
- C = 256Hz
- G = 384Hz (3:2 ratio)
- D = 288Hz (3:2 ratio from G)

#### Just Intonation
Based on pure harmonic intervals:
- C = 256Hz
- E = 320Hz (5:4 ratio)
- G = 384Hz (3:2 ratio)

#### Cosmic Octave
Based on planetary frequencies:
- Earth Day = 136.10Hz
- Sun = 126.22Hz
- Moon = 210.42Hz

## Development

### Architecture

The application follows a simple, functional design:

1. **Frequency Calculation**: Determines frequencies based on tuning system
2. **Wave Generation**: Creates sine waves using numpy
3. **Audio Playback**: Uses pydub for audio output
4. **Command Interface**: argparse for user interaction

### Key Functions

- **`generate_sine_wave()`**: Creates sine wave audio segments
- **`play_notes()`**: Plays sequences of notes
- **`main()`**: Command-line interface and argument parsing

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test with various tuning systems
5. Submit a pull request

## Troubleshooting

### Common Issues

1. **No audio output**: Check audio device and volume settings
2. **Import errors**: Ensure pydub and numpy are installed
3. **Invalid notes**: Check note names for the selected tuning system
4. **Duration too short**: Increase duration for better audio quality

### Performance Tips

- Use shorter durations for quick testing
- Use longer durations for meditation and healing
- Experiment with different tuning systems for various effects

## License

This project is open source and available under the MIT License.

## Support

For issues, questions, or contributions, please visit the [GitHub repository](https://github.com/York-Lucis/sonic-tuner) or create an issue.

---

**Author**: [York-Lucis](https://github.com/York-Lucis)  
**Repository**: [sonic-tuner](https://github.com/York-Lucis/sonic-tuner)