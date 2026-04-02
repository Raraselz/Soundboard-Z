import pyaudio
import numpy as np
import pydub
from pydub import AudioSegment
import time

FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100
CHUNK_SIZE = 1024

p = pyaudio.PyAudio()

def process_audio(in_data, frame_count, time_info, status):
    audio_chunk = AudioSegment(in_data, frame_rate=RATE, sample_width=p.get_sample_size(FORMAT), channels=CHANNELS)
    # Apply equalizer effect here
    audio_chunk = audio_chunk.high_pass_filter(1000)
    out_data = audio_chunk.raw_data
    return (out_data, pyaudio.paContinue)

stream_mic = p.open(format=FORMAT,
                    channels=CHANNELS,
                    rate=RATE,
                    output=True,
                    frames_per_buffer=CHUNK_SIZE,
                    input_device_index=5)  # Corrected microphone input device index

stream = p.open(format=FORMAT,
                channels=CHANNELS,
                rate=RATE,
                input=True,
                frames_per_buffer=CHUNK_SIZE,
                output_device_index=15)  # Corrected speaker output device index

stream_mic.start_stream()
stream.start_stream()

# Wait for stream to finish (e.g., press Ctrl+C to stop)
while stream.is_active():
    time.sleep(0.1)

stream.stop_stream()
stream.close()
stream_mic.stop_stream()
stream_mic.close()

p.terminate()
