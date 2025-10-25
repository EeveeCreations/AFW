# Beat tracking example
from __future__ import print_function
import librosa


# 1. Get the file path to the included audio example
# filename = librosa.example('vibeace', hq=True)
filename = "./examples/audio/Kevin_MacLeod_-_Vibe_Ace.mp3"
filename_01 = "./examples/audio/track01_ErosRamazotti.mp3"
filename_02 = "./examples/audio/track02_cormac_begley_start.mp3"
filename_03 = "./examples/audio/track03_rolling_stone_blues_end.mp3"
filename_04 = "./examples/audio/track04_sour_le_vent.mp3"

# 2. Load the audio as a waveform `y`
# Store the sampling rate as `sr`
y, sr = librosa.load(filename01)

# 3. Run the default beat tracker
tempo, beat_frames = librosa.beat.beat_track(y=y, sr=sr)

print('Estimated tempo: {:.2f} beats per minute'.format(tempo))
# 4. Convert the frame indices of beat events into timestamps

beat_times = librosa.frames_to_time(beat_frames, sr=sr)