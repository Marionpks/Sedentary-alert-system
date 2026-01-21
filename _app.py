import json
from os import path
from time import sleep
from threading import Thread


import winsound
from win10toast import ToastNotifier

toaster = ToastNotifier()

# assets
#SUN_VALLEY_THEME = r"sunvalley\theme\sun-valley.tcl"
#or
#SUN_VALLEY_THEME = path.join("sunvalleytheme\theme\sun-valley.tcl")

APP_ICO = path.join("assets","app.ico")
COFFEE_ICO = path.join("assets","coffe.ico")
DOLPHIN_WAV = path.join("assets","assets\assets_dolphin.wav")
#all given in capital letters to denote constants

JSDATA: dict

def load_json():
    with open("appdata.json") as jsfile:
        return json.load(jsfile)
    
def update_json(data: dict):
    with open("appdata.json", "w") as jsfile:
        json.dump(data, jsfile, indent=2)

#notifier
def _notify(
        msg, icon=COFFEE_ICO, title=None, soundfile=DOLPHIN_WAV
):
    toaster.show_toast(
        title=title if title else "Notification",
        msg=msg,
        icon_path=icon,
        threaded=True
    )

    if soundfile:
        winsound.PlaySound(soundfile,
                           flags=winsound.SND_FILENAME)

#msg as positional notifier
#icon as parameter
#title as optional and soundfile with a default value

def sed_alert():
    dt = load_json()

    if dt['sedentary_alert']:
        interval_secs = dt["interval"] * 60
        sleep(interval_secs)

        _notify(
            msg = "Blink Your Eyes, Straighten your posture" \
            "and drink some water!!"
    )
        
    #recursive call used    
    sed_alert()
