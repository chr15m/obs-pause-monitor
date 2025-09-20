# obs-pause-monitor

An OBS Python script that displays a large "PAUSED" overlay on screen when recording is paused.

![Screenshot of the PAUSED sign](./screenshot.png)

I made this because I kept forgetting I had paused the recording.

## Installation

1.  Make sure you have a Python interpreter installed and configured in OBS under `Tools > Scripts > Python Settings`. You may also need to install tkinter (`apt install python3-tk`).
2.  Download the [`obs_status_monitor.py`](obs_status_monitor.py) script.
3.  In OBS, go to `Tools > Scripts`.
4.  Click the `+` button and select the `obs_status_monitor.py` file.

## Usage

The overlay will automatically appear at the top-center of your screen whenever you pause an active recording. It will disappear when you resume recording or stop.

## Setting up Pause/Resume Hotkeys

To easily pause and resume recording, you can set up hotkeys in OBS:

1.  Go to `OBS > Settings > Hotkeys`.
2.  In the filter box, search for "Pause Recording" and assign a hotkey.
3.  Search for "Unpause Recording" and assign another hotkey.

If you assign the same hotkey to both it will act as a toggle. I use `ctrl-shift-spacebar`.
