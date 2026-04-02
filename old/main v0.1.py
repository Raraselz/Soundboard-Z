import pyaudio
import wave

p = pyaudio.PyAudio()

FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100

music_file = wave.open('sample.wav', 'rb')
print(music_file.getnchannels())
stream = p.open(format=FORMAT,
               channels=CHANNELS,
               rate=RATE,
               output=True,
               frames_per_buffer=1024,
               output_device_index=15)


data = music_file.readframes(1024)
while data:
    stream.write(data)
    data = music_file.readframes(1024)


    