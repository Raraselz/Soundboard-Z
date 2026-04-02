import pyaudio

p = pyaudio.PyAudio()
a = p.get_device_info_by_index(15)
print(a)