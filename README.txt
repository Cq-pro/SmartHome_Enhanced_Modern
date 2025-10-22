
# SmartHome_Enhanced (Modern UI + Simple SFX)

## Dependencies (install once)
pip install pygame SpeechRecognition pyaudio

> If PyAudio fails to install, download a matching .whl and install:
> pip install PyAudio‑0.2.11‑cp310‑cp310‑win_amd64.whl

## Run
python smart_home.py

## Use
- Press SPACE to start voice recognition, then say commands in Chinese:
  - 打开灯 / 关闭灯
  - 打开风扇 / 关闭风扇
  - 打开窗户 / 关闭窗户
- Keyboard shortcuts (immediate toggle without voice):
  - L: toggle lamp
  - F: toggle fan
  - W: toggle window
- ESC or window close to quit.

## Notes
- This is a purely local demo with a modern, clean visual style.
- Sound effects: 'ding' for ON, 'click' for OFF.
