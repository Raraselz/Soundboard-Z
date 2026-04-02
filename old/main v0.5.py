import pyaudio
import wave

p = pyaudio.PyAudio()

FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100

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
    stream.write(data)


    