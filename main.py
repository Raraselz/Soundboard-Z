# IMPORTS

import sys
import os
import random
import json
from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *
from PySide6.QtUiTools import QUiLoader
from time import *
import threading
from pygame import mixer

# CONSTANTS

soundboard_window_uifilename = 'sb.ui'
soundboard_edit_dialogue_filename = 'sb_edit_dialogue.ui'
soundboard_save_dialogue_filename = 'sb_save_dialogue.ui'
version = 'unreleased'
loader = QUiLoader()

playpause_button_sspause = 'font: 700 12pt "Helvetica"; color: rgb(255, 255, 255); background-color: rgb(209, 167, 0);'
playpause_button_ssplay = 'font: 700 12pt "Helvetica"; color: rgb(255, 255, 255); background-color: rgb(3, 179, 0);'
soundboard_button_ss = 'font: 11pt "Helvetica"; color: rgb(255, 255, 255); font-style: italic'
soundboard_button_ss_editing = 'font: 11pt "Helvetica"; color: rgb(255, 255, 255); font-style: italic; background-color: #871e0c'
soundboard_button_ss_editing_clicked = 'font: 11pt "Helvetica"; color: rgb(255, 255, 255); font-style: italic; background-color: #e37507'
soundboard_button_ss_playing = 'font: 11pt "Helvetica"; color: rgb(255, 255, 255); font-style: italic; background-color: #22781e'

# BOOLS

editing = False
playing = False
paused = False
currently_selected_soundboard = 0
e_x = 0; e_y = 0
loaded_soundboard = []

# FUNCTIONS

def toggleEdit():
    global editing
    if playing:
        stopCurrentlyPlaying()
    if editing:
        editing = False
        for y in soundboard_window.button_grid:
            for x in y:
                x.setStyleSheet(soundboard_button_ss)
        print(' >D Editing is now DISABLED!')
        soundboard_edit_dialogue.hide()
    else:
        editing = True
        for y in soundboard_window.button_grid:
            for x in y:
                x.setStyleSheet(soundboard_button_ss_editing)
        print(' >D Editing is now ENABLED!')

def initializeSoundboardStyle():
    for y in soundboard_window.button_grid:
        for x in y:
            x.setStyleSheet(soundboard_button_ss)

def resetColors():
    global editing
    if editing:
        for y in soundboard_window.button_grid:
            for x in y:
                x.setStyleSheet(soundboard_button_ss_editing)
    else:
        for y in soundboard_window.button_grid:
            for x in y:
                x.setStyleSheet(soundboard_button_ss)

def soundboardButtonClicked(address: tuple):
    global editing, playing, e_x, e_y
    x = address[0]; y = address[1]
    print(" >D Soundboard Button Clicked at X: " + str(x) + " Y: " + str(y))
    if editing:
        found_already_existing = False
        resetColors()
        e_x = x; e_y = y
        for elem in loaded_soundboard:
            if x == elem['x'] and y == elem['y']:
                found_already_existing = True
                soundboard_edit_dialogue.l_displaytitle.setText(elem['displayTitle'])
                soundboard_edit_dialogue.l_fileaddress.setText(elem['fileAddress'])
        if found_already_existing == False:
            soundboard_edit_dialogue.l_displaytitle.setText("")
            soundboard_edit_dialogue.l_fileaddress.setText("")
            
        soundboard_edit_dialogue.show()
        soundboard_edit_dialogue.setWindowTitle("SBZ | Editing X: " + str(x) + " Y: " + str(y))
        soundboard_edit_dialogue.activateWindow()

        soundboard_window.button_grid[y][x].setStyleSheet(soundboard_button_ss_editing_clicked)
    else:
        if playing:
            stopCurrentlyPlaying()
        loaded = False
        for elem in loaded_soundboard:
            if elem['x'] == x and elem['y'] == y:
                loaded = True
                try:
                    mixer.music.load(elem['fileAddress'])
                except: QMessageBox.critical(soundboard_window, 'SBZ | Error', 'The selected tile has an invalid address!')
        if loaded == False:
            print(' >D Tile not assigned')
            QMessageBox.critical(soundboard_window, 'SBZ | Error', 'The selected tile has no assigned sound!')
            return 0
        try: mixer.music.play()
        except: pass
        soundboard_window.button_grid[y][x].setStyleSheet(soundboard_button_ss_playing)
        playing = True

def bindSoundboardButton(address: tuple):
    button = soundboard_window.button_grid[address[1]][address[0]]
    button.clicked.connect(lambda: soundboardButtonClicked(address))

def soundboardEditDialogueXButton():
    resetColors()

def soundboardEditDialogueDone():
    global soundboard_edit_dialogue, e_x, e_y
    for elem in loaded_soundboard:
        if elem['x'] == e_x and elem['y'] == e_y:
            loaded_soundboard.remove(elem)
    loaded_soundboard.append({
        "x": e_x,
        "y": e_y,
        "displayTitle": soundboard_edit_dialogue.l_displaytitle.toPlainText(),
        "fileAddress": soundboard_edit_dialogue.l_fileaddress.text()
    })
    soundboard_window.button_grid[e_y][e_x].setText(soundboard_edit_dialogue.l_displaytitle.toPlainText())
    soundboard_edit_dialogue.hide()
    resetColors()

def stopCurrentlyPlaying():
    global playing, soundboard_window
    soundboard_window.b_pauseplay.setStyleSheet(playpause_button_sspause)
    soundboard_window.b_pauseplay.setText('Pause')
    resetColors()
    mixer.music.stop()
    mixer.music.unload()
    playing = False

def volumeSliderChanged(value):
    global soundboard_window, mixer
    soundboard_window.volume_label.setText(str(value))
    mixer.music.set_volume(value/100)
    
def playPauseButtonClicked():
    global soundboard_window, paused, mixer
    if playing:
        if paused:
            paused = False
            soundboard_window.b_pauseplay.setStyleSheet(playpause_button_sspause)
            soundboard_window.b_pauseplay.setText('Pause')
            mixer.music.unpause()
        else:
            paused = True
            soundboard_window.b_pauseplay.setStyleSheet(playpause_button_ssplay)
            soundboard_window.b_pauseplay.setText('Play')
            mixer.music.pause()

def firstSaveButton():
    soundboard_save_dialogue.show()

def saveSoundboard():
    global soundboard_save_dialogue, loaded_soundboard
    name_to_save = soundboard_save_dialogue.i_sbname.text()
    with open('soundboards/' + name_to_save + '.json', 'w') as file:
        json.dump(loaded_soundboard, file, indent=4)
    refreshSoundboards()
    combo_box = soundboard_window.cmb_selectsb
    combo_box.setCurrentText(name_to_save)
    soundboard_save_dialogue.hide()


def cancelSaveSoundboard():
    pass

def refreshSoundboards():
    global soundboard_window
    combo_box = soundboard_window.cmb_selectsb
    files = os.listdir('soundboards')
    json_files = [os.path.splitext(f)[0] for f in files if f.endswith('.json')]
    combo_box.clear()
    for json_file in json_files:
        combo_box.addItem(json_file)

def soundboardChanged():
    global soundboard_window, loaded_soundboard, currently_selected_soundboard
    if currently_selected_soundboard == 1: # just cleared
        currently_selected_soundboard = 0
        return 0
    if playing:
        stopCurrentlyPlaying()
    cmb = soundboard_window.cmb_selectsb
    currently_selected_soundboard = cmb.currentText()
    with open("soundboards/" + currently_selected_soundboard + '.json', 'r') as file:
        loaded_soundboard = json.load(file)
    refreshSoundboard()

def refreshSoundboard():
    global soundboard_window, loaded_soundboard
    clearSoundboard(1)
    for elem in loaded_soundboard:
        soundboard_window.button_grid[elem['y']][elem['x']].setText(elem['displayTitle'])

def clearSoundboard(action: int):
    ## ACTION ## ~ 
    # 1 - clear button text only
    # 2 - create new soundboard (! erases loaded_soundboard too !)

    global soundboard_window, loaded_soundboard, currently_selected_soundboard
    for y in range(5):
        for x in range(6):
            soundboard_window.button_grid[y][x].setText('')
    if action == 2: 
        loaded_soundboard = []
        currently_selected_soundboard = 1 # JUST CLEARED
        soundboard_window.cmb_selectsb.setCurrentIndex(-1)

def exit_():
    sys.exit(200)

# CLASSES

class SoundboardWindow(QMainWindow):
    def __init__(self):
        super(SoundboardWindow, self).__init__()
        self.ui = loader.load(soundboard_window_uifilename)
        
        self.setCentralWidget(self.ui)
        self.setFixedSize(790, 600)

        self.button_grid = [[],[],[],[],[],[]]
        self.button_grid[0].append(self.findChild(QWidget, 'sbb_x1y1'))
        self.button_grid[0].append(self.findChild(QWidget, 'sbb_x2y1'))
        self.button_grid[0].append(self.findChild(QWidget, 'sbb_x3y1'))
        self.button_grid[0].append(self.findChild(QWidget, 'sbb_x4y1'))
        self.button_grid[0].append(self.findChild(QWidget, 'sbb_x5y1'))
        self.button_grid[0].append(self.findChild(QWidget, 'sbb_x6y1'))

        self.button_grid[1].append(self.findChild(QWidget, 'sbb_x1y2'))
        self.button_grid[1].append(self.findChild(QWidget, 'sbb_x2y2'))
        self.button_grid[1].append(self.findChild(QWidget, 'sbb_x3y2'))
        self.button_grid[1].append(self.findChild(QWidget, 'sbb_x4y2'))
        self.button_grid[1].append(self.findChild(QWidget, 'sbb_x5y2'))
        self.button_grid[1].append(self.findChild(QWidget, 'sbb_x6y2'))

        self.button_grid[2].append(self.findChild(QWidget, 'sbb_x1y3'))
        self.button_grid[2].append(self.findChild(QWidget, 'sbb_x2y3'))
        self.button_grid[2].append(self.findChild(QWidget, 'sbb_x3y3'))
        self.button_grid[2].append(self.findChild(QWidget, 'sbb_x4y3'))
        self.button_grid[2].append(self.findChild(QWidget, 'sbb_x5y3'))
        self.button_grid[2].append(self.findChild(QWidget, 'sbb_x6y3'))

        self.button_grid[3].append(self.findChild(QWidget, 'sbb_x1y4'))
        self.button_grid[3].append(self.findChild(QWidget, 'sbb_x2y4'))
        self.button_grid[3].append(self.findChild(QWidget, 'sbb_x3y4'))
        self.button_grid[3].append(self.findChild(QWidget, 'sbb_x4y4'))
        self.button_grid[3].append(self.findChild(QWidget, 'sbb_x5y4'))
        self.button_grid[3].append(self.findChild(QWidget, 'sbb_x6y4'))

        self.button_grid[4].append(self.findChild(QWidget, 'sbb_x1y5'))
        self.button_grid[4].append(self.findChild(QWidget, 'sbb_x2y5'))
        self.button_grid[4].append(self.findChild(QWidget, 'sbb_x3y5'))
        self.button_grid[4].append(self.findChild(QWidget, 'sbb_x4y5'))
        self.button_grid[4].append(self.findChild(QWidget, 'sbb_x5y5'))
        self.button_grid[4].append(self.findChild(QWidget, 'sbb_x6y5'))

        self.b_edit = self.findChild(QWidget, 'b_edit')
        self.b_stop = self.findChild(QWidget, 'b_stop')
        self.b_pauseplay = self.findChild(QWidget, 'b_pauseplay')

        self.b_new = self.findChild(QWidget, 'b_new')
        self.b_save = self.findChild(QWidget, 'b_save')
        
        self.slider_volume = self.findChild(QWidget, 'slider_volume')
        self.volume_label = self.findChild(QWidget, 'volume_label')

        self.cmb_selectsb = self.findChild(QWidget,'cmb_selectsb')


        self.setWindowTitle('SBZ | Soundboard Z | unreleased')
                
    
    def resizeEvent(self, event):
        new_size = event.size()

        # Widget Adjustments
        # ...

        super(SoundboardWindow, self).resizeEvent(event)

    def closeEvent(self, event):
        exit_()


class SoundboardEditDialogue(QMainWindow):
    def __init__(self):
        super(SoundboardEditDialogue, self).__init__()
        self.ui = loader.load(soundboard_edit_dialogue_filename)
        
        self.setCentralWidget(self.ui)
        self.setFixedSize(382, 165)

        self.b_filedialog = self.findChild(QWidget, 'b_filedialog')
        self.b_done = self.findChild(QWidget, 'b_done')
        self.l_fileaddress = self.findChild(QWidget, 'l_fileaddress')
        self.l_displaytitle = self.findChild(QWidget, 'l_displaytitle')

        self.setWindowTitle('SBZ | - | unreleased')
    
    def getFileAddr(self):
        options = QFileDialog.Options()
        fileFilter = "Supported Audio Files (*.mp3 *.wav *.ogg)"
        file_address, _ = QFileDialog.getOpenFileName(self, "Select File Address", "", fileFilter, options=options)
        if file_address:
            self.l_fileaddress.setText(file_address)

    def closeEvent(self, event):
        soundboardEditDialogueXButton()

class SoundboardSaveDialogue(QMainWindow):
    def __init__(self):
        super(SoundboardSaveDialogue, self).__init__()
        self.ui = loader.load(soundboard_save_dialogue_filename)
        
        self.setCentralWidget(self.ui)
        self.setFixedSize(382, 94)

        self.i_sbname = self.findChild(QWidget, 'i_sbname')
        self.b_save = self.findChild(QWidget, 'b_save')
        self.b_cancel = self.findChild(QWidget, 'b_cancel')

        self.setWindowTitle('SBZ | Save Soundboard | unreleased')
    
    def getFileAddr(self):
        options = QFileDialog.Options()
        fileFilter = "Supported Audio Files (*.mp3 *.wav *.ogg)"
        file_address, _ = QFileDialog.getOpenFileName(self, "Select File Address", "", fileFilter, options=options)
        if file_address:
            self.l_fileaddress.setText(file_address)

    def closeEvent(self, event):
        soundboardEditDialogueXButton()

# MAIN CODE

app = QApplication(sys.argv)
app.setStyle('Fusion')
soundboard_window = SoundboardWindow()
soundboard_edit_dialogue = SoundboardEditDialogue()
soundboard_save_dialogue = SoundboardSaveDialogue()

# FIXED BINDS

soundboard_window.b_edit.clicked.connect(lambda: toggleEdit())
soundboard_window.b_stop.clicked.connect(lambda: stopCurrentlyPlaying())
soundboard_window.b_pauseplay.clicked.connect(lambda: playPauseButtonClicked())
for y in range(5):
    for x in range(6):
        bindSoundboardButton((x, y))
soundboard_window.b_save.clicked.connect(lambda: firstSaveButton())
soundboard_window.b_new.clicked.connect(lambda: clearSoundboard(2))

soundboard_window.cmb_selectsb.currentIndexChanged.connect(lambda: soundboardChanged())

soundboard_edit_dialogue.b_filedialog.clicked.connect(lambda: soundboard_edit_dialogue.getFileAddr())
soundboard_edit_dialogue.b_done.clicked.connect(lambda: soundboardEditDialogueDone())

soundboard_save_dialogue.b_save.clicked.connect(lambda: saveSoundboard())
soundboard_save_dialogue.b_cancel.clicked.connect(lambda: cancelSaveSoundboard())

soundboard_window.slider_volume.valueChanged.connect(volumeSliderChanged)

mixer.init(devicename="CABLE Input (VB-Audio Virtual Cable)")
soundboard_window.show()
initializeSoundboardStyle()
refreshSoundboards()

sys.exit(app.exec())