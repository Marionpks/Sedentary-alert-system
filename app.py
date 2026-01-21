from tkinter import Tk, ttk, StringVar, IntVar

from _app import *

JSDATA = load_json()

App = Tk()
App.title("Sedentary Alert")
App.iconbitmap(APP_ICO)
App.resizable(False, False) #we cant resize the x or y axis

#App.tk.call("source", SUN_VALLEY_THEME)
#App.tk.call("set_theme", "light")


#user interface
frame = ttk.Frame(App, padding=10)
frame.grid(row=0, column=0, padx=10, pady=10)

#checkbox
sedentary_alert = IntVar()
sedentary_alert.set(
    1 if JSDATA["sedentary_alert"] else 0
)

def toggle_sed_alert():
    JSDATA["sedentary_alert"] = bool(sedentary_alert.get())
    update_json(JSDATA)
#toggling the checkbutton prints 1 when checked and 0 when unchecked

    if JSDATA["sedentary_alert"] and\
        not SED_THREAD.is_alive():
        init_sed_thread()
        SED_THREAD.start()

#checkbutton
sed_check = ttk.Checkbutton(
    frame, variable=sedentary_alert,
    text = "Sedentary Alert", command=toggle_sed_alert
)
sed_check.grid(row=0, column=0, columnspan=2, pady=10)

#label
sed_lbl = ttk.Label(frame,text="Interval")
sed_lbl.grid(row=1, column=0, pady=5)

#dropdown menu
interval_options = ["15 Min", "20 Min", "30 Min", "45 Min"]
interval_period = StringVar()


def interval_change(interval):
    JSDATA["interval"] = int(interval.split()[0])
    update_json(JSDATA)

#updated due to error since interval_optiona is a list whereas here tkinter tries to 
#run it as a set which leads to error

interval_dropdown = ttk.OptionMenu(
    frame, interval_period, "Select", *interval_options,
    command=interval_change
)
interval_dropdown.grid(row=1, column=1, padx=(10, 0), pady=5)

interval_period.set(f"{JSDATA['interval']} Min")

#sed_alert() caused error due to the fn going to sleep on its own

#so we use
#threading
def init_sed_thread():
    global SED_THREAD
    SED_THREAD = Thread(
        target = sed_alert,
        daemon=True
    )

init_sed_thread()

if JSDATA["sedentary_alert"]:
    SED_THREAD.start()

App.mainloop()