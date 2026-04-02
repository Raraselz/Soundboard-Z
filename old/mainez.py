import pygame
import pygame._sdl2.audio as sdl2_audio
from time import sleep


def play(file_path: str, device):
    print("Play: {}\r\nDevice: {}".format(file_path, device))
    pygame.mixer.init(devicename="CABLE Input (VB-Audio Virtual Cable)")
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()
    try:
        while True:
            sleep(0.1)
    except KeyboardInterrupt:
        pass
    pygame.mixer.quit()

play('REDACTED', 'CABLE Input (VB-Audio Virtual Cable)')