import obspython as obs
import tkinter as tk
import threading

# --- Tkinter Overlay Class ---
class OBSOverlay:
    def __init__(self):
        self.root = None
        self.thread = None
        self.running = False
        self.label = None

    def create_overlay(self):
        self.root = tk.Tk()
        self.root.attributes('-topmost', True)
        self.root.overrideredirect(True)

        # For Linux, wait for the window to be visible before setting alpha
        self.root.wait_visibility(self.root)
        self.root.attributes('-alpha', 0.7)

        # Attempt to make the window click-through (behavior may depend on window manager)
        self.root.attributes('-type', 'splash')

        # The '-transparentcolor' attribute is Windows-specific and causes errors on Linux.
        # self.root.attributes('-transparentcolor', 'black')
        self.root.config(bg='black')

        self.label = tk.Label(self.root, text="", font=("Arial", 48, "bold"))
        self.label.pack(padx=10, pady=5)
        self.running = True

        self.update_display()
        self.root.mainloop()

    def update_display(self):
        if self.running and self.root:
            is_recording = obs.obs_frontend_recording_active()
            is_paused = obs.obs_frontend_recording_paused()

            if is_recording and not is_paused:
                self.root.withdraw()
            else:
                if is_recording and is_paused:
                    self.label.config(text="PAUSED", bg="red", fg="white")
                else:  # Not recording, so stopped
                    self.label.config(text="STOPPED", bg="red", fg="white")

                self.root.update_idletasks()
                screen_width = self.root.winfo_screenwidth()
                window_width = self.root.winfo_reqwidth()
                x = (screen_width // 2) - (window_width // 2)
                self.root.geometry(f"+{x}+20")
                self.root.deiconify()

            self.root.after(500, self.update_display)

    def show(self):
        if self.thread is None or not self.thread.is_alive():
            self.thread = threading.Thread(target=self.create_overlay)
            self.thread.daemon = True
            self.thread.start()

    def hide(self):
        self.running = False
        if self.root:
            self.root.quit()

# --- Global overlay instance ---
overlay = OBSOverlay()

def script_description():
    """Provides a description of the script for the OBS UI."""
    return "Displays an on-screen overlay showing the current recording state (RECORDING, PAUSED, STOPPED)."

def script_load(settings):
    """Called when the script is loaded."""
    print("OBS Status Overlay: Script loaded.")
    overlay.show()

def script_unload():
    """Called when the script is unloaded."""
    overlay.hide()
    print("OBS Status Overlay: Script unloaded.")
