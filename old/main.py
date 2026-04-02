import pyaudio
import numpy as np
import pydub
from pydub import AudioSegment
import time

FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100

p = pyaudio.PyAudio()

stream_mic = p.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    input=True,
                    frames_per_buffer=1024,
                    input_device_index=15)

stream = p.open(format=FORMAT,
                channels=CHANNELS,
                rate=RATE,
                output=True,
                frames_per_buffer=1024,
                output_device_index=5)

while True:
    data = stream_mic.read(1024)
    audio_chunk = AudioSegment(data, frame_rate=RATE, sample_width=p.get_sample_size(FORMAT), channels=CHANNELS)
    # Apply equalizer effect here
    audio_chunk = audio_chunk.high_pass_filter(1000)
    stream.write(audio_chunk.raw_data)

    # Add a delay to allow time for the audio chunk to be played
    time.sleep(audio_chunk.duration_seconds)