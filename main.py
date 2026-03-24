# -*- coding: utf-8 -*-
import sys
import os
import time
import random
import zlib
import base64
import hashlib

PAYLOAD = (
    "eNotkLFOw0AQRL+IeoXyIakpUtGlQAkgZH8ABchOjNKQOxzHdzZRfmLmtzJ7INkr3e7M7Ltj"
    "5shJf2TABw6GlhfDjmfsObDnRdMBO3TGb32lF1UTEzrmOzcEaQJ/iiPbcvX88vSwetuut68be"
    "zReGazkjcppORozGk6yHxcmy+TzVESStNij5kkNCaPIetRqdQXMZYJIcv1qlIWXTVFfjE7jjK"
    "jwab5Muihjw1l5PWeH84jZb4vm3vheFgWJTyX2rCrZP6w8hc232V8Jghg0rf2FRr1X7RIcHBa"
    "V6Zh4LI7gt0B1A8kA5KE="
)

RESET = "\033[0m"
COLORS = {
    "g": "\033[92m",
    "G": "\033[32m",
    "y": "\033[93m",
    "r": "\033[91m",
    "c": "\033[96m",
    "w": "\033[97m",
    "d": "\033[90m",
}

def _enable_ansi():
    if os.name == "nt":
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            handle = kernel32.GetStdHandle(-11)
            mode = ctypes.c_uint32()
            if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
                kernel32.SetConsoleMode(handle, mode.value | 0x0004)
        except Exception:
            pass

def _supports_ansi():
    return sys.stdout.isatty()

def _c(text, color=None):
    if _supports_ansi() and color in COLORS:
        return COLORS[color] + text + RESET
    return text

def _write(text):
    sys.stdout.write(text)
    sys.stdout.flush()

def _type_line(text, delay=0.008, color=None):
    if _supports_ansi() and color in COLORS:
        _write(COLORS[color])
    for ch in text:
        _write(ch)
        time.sleep(delay)
    if _supports_ansi() and color in COLORS:
        _write(RESET)
    _write("\n")

def _blink(text, times=3, delay=0.10, color="g"):
    for _ in range(times):
        _write("\r" + _c(text, color) + "   ")
        time.sleep(delay)
        _write("\r" + " " * (len(text) + 4))
        time.sleep(delay)
    _write("\r" + _c(text, color) + "\n")

def _progress(label, steps=28, color="c"):
    for i in range(steps + 1):
        filled = int(28 * i / steps)
        empty = 28 - filled
        bar = "█" * filled + "░" * empty
        pct = int(100 * i / steps)
        _write("\r" + _c(f"[{bar}] {pct:3d}%  {label}", color))
        time.sleep(0.02 + random.random() * 0.015)
    _write("\n")

def _frame(title, width=78):
    _write(_c("+" + "-" * (width - 2) + "+", "d") + "\n")
    _write(_c("|", "d") + title.center(width - 2) + _c("|", "d") + "\n")
    _write(_c("+" + "-" * (width - 2) + "+", "d") + "\n")

def _matrix_frame(width=72, height=14):
    chars = "01ABCDEF#$%&@*/\\<>[]{}"
    rows = []
    use_color = _supports_ansi()

    for _ in range(height):
        row = []
        for __ in range(width):
            ch = random.choice(chars)
            if use_color:
                roll = random.random()
                if roll < 0.05:
                    row.append(COLORS["w"] + ch + RESET)
                elif roll < 0.18:
                    row.append(COLORS["g"] + ch + RESET)
                else:
                    row.append(COLORS["G"] + ch + RESET)
            else:
                row.append(ch)
        rows.append("".join(row))
    return "\n".join(rows)

def _matrix(frames=12, width=72, height=14, delay=0.06):
    for _ in range(frames):
        if _supports_ansi():
            _write("\033[H")
        _write(_matrix_frame(width, height))
        _write("\n" + _c("[kernel] shadow injector :: trust-boundary emulation", "d") + "\n")
        time.sleep(delay)

def _reveal():
    raw = base64.b64decode(PAYLOAD.encode("ascii"))
    packed = zlib.decompress(raw)
    key = 23
    data = bytes(b ^ key for b in packed)

    junk = 0
    for i in range(4):
        for j in range(7):
            junk ^= ((i + j + len(data)) & 0x3F)
    junk ^= junk

    return bytes(b ^ junk for b in data).decode("utf-8")

def main():
    _enable_ansi()

    try:
        if _supports_ansi():
            _write("\033[2J\033[H\033[?25l")

        _frame("SHADOW.KERNEL // VISUAL INTRUSION LAYER")
        _blink("[*] bootstrapping pseudo-encrypted payload...", times=3, delay=0.11, color="y")
        _type_line(
            f"session.id = {hashlib.sha256(b'ghost-session').hexdigest()[:16]}",
            delay=0.003,
            color="d",
        )
        _type_line(
            f"env.mask   = {hashlib.sha256(os.getcwd().encode()).hexdigest()[:16]}",
            delay=0.003,
            color="d",
        )

        _progress("injecting loader hooks", color="c")
        _progress("bypassing trust boundary", color="g")
        _progress("correlating social vector", color="y")

        _write("\n")
        _matrix(frames=14, width=74, height=15, delay=0.06)

        _write("\n")
        _blink("[+] target narrative reconstructed", times=3, delay=0.08, color="g")
        _blink("[+] operator awareness injected", times=3, delay=0.08, color="c")
        _blink("[!] root cause: social engineering", times=4, delay=0.08, color="r")

        _write("\n")
        _frame("FINAL MESSAGE")
        _type_line(_reveal(), delay=0.007, color="w")

    finally:
        if _supports_ansi():
            _write(RESET + "\033[?25h\n")
        else:
            _write("\n")

if __name__ == "__main__":
    main()
