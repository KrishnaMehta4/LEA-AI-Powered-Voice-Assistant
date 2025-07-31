import os
import eel

from engine.features import *
from engine.command import *
  

def start():
    eel.init("www")
    playAssistantSound()
# os.system('start msedge.exe --app="http://127.0.0.1:5500/www/index.html"')  ....as it's not supporting microphone when backend is connected to frontend
# eel.start('index.html', mode=None, host='localhost', block=True)........as chrome is launching it in app mode
    eel.start('index.html', mode='chrome', host='localhost', port=8000, block=True)
