import tkinter as tk
import time
import ctypes

SendInput = ctypes.windll.user32.SendInput
PUL = ctypes.POINTER(ctypes.c_ulong)

class KeyBdInput(ctypes.Structure):
    _fields_ = [("wVk", ctypes.c_ushort), ("wScan", ctypes.c_ushort),
                ("dwFlags", ctypes.c_ulong), ("time", ctypes.c_ulong), ("dwExtraInfo", PUL)]

class HardwareInput(ctypes.Structure):
    _fields_ = [("uMsg", ctypes.c_ulong), ("wParamL", ctypes.c_short), ("wParamH", ctypes.c_ushort)]

class MouseInput(ctypes.Structure):
    _fields_ = [("dx", ctypes.c_long), ("dy", ctypes.c_long), ("mouseData", ctypes.c_ulong),
                ("dwFlags", ctypes.c_ulong), ("time", ctypes.c_ulong), ("dwExtraInfo", PUL)]

class Input_I(ctypes.Union):
    _fields_ = [("ki", KeyBdInput), ("mi", MouseInput), ("hi", HardwareInput)]

class Input(ctypes.Structure):
    _fields_ = [("type", ctypes.c_ulong), ("ii", Input_I)]

def tap_key(scan_code, extended=False, delay=0.06):
    extra = ctypes.c_ulong(0)
    flags_down = 0x0008 | (0x0001 if extended else 0)
    flags_up = 0x0008 | 0x0002 | (0x0001 if extended else 0)

    ii_ = Input_I()
    ii_.ki = KeyBdInput(0, scan_code, flags_down, 0, ctypes.pointer(extra))
    x = Input(ctypes.c_ulong(1), ii_)
    SendInput(1, ctypes.pointer(x), ctypes.sizeof(x))
    time.sleep(delay)

    ii_.ki = KeyBdInput(0, scan_code, flags_up, 0, ctypes.pointer(extra))
    x = Input(ctypes.c_ulong(1), ii_)
    SendInput(1, ctypes.pointer(x), ctypes.sizeof(x))
    time.sleep(delay)

SCAN_CODES = {
    '0': 0x0B, '1': 0x02, '2': 0x03, '3': 0x04, '4': 0x05,
    '5': 0x06, '6': 0x07, '7': 0x08, '8': 0x09, '9': 0x0A
}

def execute_cheat(number_str):
    status_label.config(text="3秒後に自動入力！ゲーム画面をクリック！", fg="#00ffcc")
    root.update()
    time.sleep(3.0)

    tap_key(0x48, True, 0.14)
    time.sleep(0.45)
    tap_key(0x48, True, 0.14)
    time.sleep(0.35)

    for ch in number_str:
        if ch in SCAN_CODES:
            tap_key(SCAN_CODES[ch], False, 0.06)

    tap_key(0x1C, False, 0.12)
    status_label.config(text=f"完了: {number_str}", fg="#88ff88")

CHEATS = [
    ("体力・アーマー全回復 + 武器2", "4825550100"),
    ("体力・アーマー全回復のみ", "3625550100"),
    ("手配度ゼロ", "2675550100"),
    ("NRG 900 (バイク)", "6255550100"),
    ("Sanchez (オフロードバイク)", "6255550150"),
    ("Annihilator (戦闘ヘリ)", "3595550100"),
    ("Comet (スポーツカー)", "2275550175"),
    ("Turismo (スーパーカー)", "2275550147"),
    ("天候変更", "4685550100")
]

root = tk.Tk()
root.title("GTA IV CHEAT LAUNCHER")
root.geometry("360x480")
root.configure(bg="#121212")
root.attributes("-topmost", True)

tk.Label(root, text="GTA IV CHEAT TOOL", font=("Consolas", 16, "bold"), bg="#121212", fg="#00ffcc").pack(pady=12)
status_label = tk.Label(root, text="ボタンを押して3秒以内にゲーム画面をクリック", font=("Meiryo", 9), bg="#121212", fg="#aaaaaa")
status_label.pack(pady=4)

for name, code in CHEATS:
    btn = tk.Button(
        root, text=f"{name}  [{code}]", font=("Meiryo", 10, "bold"),
        bg="#1e1e1e", fg="#ffffff", activebackground="#00ffcc", activeforeground="#000000",
        relief="flat", width=36, height=1, cursor="hand2",
        command=lambda c=code: execute_cheat(c)
    )
    btn.pack(pady=4)

root.mainloop()
