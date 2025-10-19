from tkinter import font, ttk, simpledialog
import tkinter as tk
import pygame
import sys
import os

# Initialize pygame mixer for alarm
pygame.mixer.pre_init(44100, -16, 2, 2048)
pygame.mixer.init()
pygame.mixer.music.set_volume(10.0)

# Load alarm sound (make sure you have assets/alert.wav)
ALARM_SOUND_PATH = os.path.join("assets", "alert.wav")
if os.path.exists(ALARM_SOUND_PATH):
    alert = pygame.mixer.Sound(ALARM_SOUND_PATH)
else:
    alert = None

class Timer(tk.Frame):
    def __init__(self, parent, minutes, seconds, *args, **kwargs):
        tk.Frame.__init__(self, parent, *args, **kwargs)
        self.parent = parent

        # * Configure the display window
        self.parent.attributes("-fullscreen", True)
        self.parent.configure(background="blue")

        # * Timer variables
        self.iMin = minutes
        self.iSec = seconds
        self.wMin = self.iMin
        self.wSec = self.iSec
        self.working = 0

        # * Configure font and label
        self.fnt = font.Font(family="Helvetica", size=300, weight="bold")
        self.txt = tk.StringVar()
        self.lbl = ttk.Label(root, textvariable=self.txt, font=self.fnt, foreground="white", background="black")
        self.txt.set(f"{self.iMin:02}:{self.iSec:02}")
        self.lbl.place(relx=0.5, rely=0.5, anchor="center")

        # * Bind hotkeys
        self.parent.bind("<x>", self.quit_all)
        self.parent.bind("<F1>", self.go_stop)
        self.parent.bind("<F2>", self.reset)
        self.parent.bind("<Button-3>", self.popup_menu)

        # * Right-click popup menu
        self.menu = tk.Menu(self.parent, tearoff=0)
        self.menu.add_command(label="Start/Stop (F1)", command=self.go_stop)
        self.menu.add_command(label="Reset (F2)", command=self.reset)
        self.menu.add_separator()
        self.menu.add_command(label="Exit (X)", command=self.quit_all)

    # Start/Stop timer
    def go_stop(self, *args):
        if self.working == 1:
            self.working = 0
        else:
            self.working = 1
            self.parent.after(500, self.run_timer)

    # Reset timer
    def reset(self, *args):
        self.working = 0
        self.wMin = self.iMin
        self.wSec = self.iSec
        self.txt.set(f"{self.iMin:02}:{self.iSec:02}")

    # Exit
    def quit_all(self, *args):
        self.parent.destroy()

    # Countdown logic
    def run_timer(self):
        if self.working == 1:
            if self.wMin == 0 and self.wSec == 0:
                self.txt.set("00:00")
                self.flash()
                self.play_alarm()
            else:
                self.txt.set(f"{self.wMin:02}:{self.wSec:02}")
                if self.wSec == 0:
                    self.wMin -= 1
                    self.wSec = 59
                else:
                    self.wSec -= 1
                self.parent.after(1000, self.run_timer)

    # Play alarm
    def play_alarm(self):
        if alert:
            alert.play()

    # Flash timer text
    def flash(self):
        if self.working == 1:
            current_colour = str(self.lbl.cget("foreground"))
            next_colour = "grey" if current_colour == "white" else "white"
            self.lbl.configure(foreground=next_colour)
            self.parent.after(1000, self.flash)
        else:
            self.lbl.configure(foreground="white")

    # Right-click popup menu
    def popup_menu(self, event):
        self.menu.tk_popup(event.x_root, event.y_root)


if __name__ == "__main__":
    root = tk.Tk()

    # Ask user for minutes and seconds at startup
    root.withdraw()  # Hide main window during input
    while True:
        try:
            mins = simpledialog.askinteger("Input", "Enter minutes:", minvalue=0)
            secs = simpledialog.askinteger("Input", "Enter seconds:", minvalue=0, maxvalue=59)
            if mins is not None and secs is not None:
                break
        except Exception:
            pass
    root.deiconify()  # Show main window

    Timer(root, mins, secs).pack()
    root.mainloop()
