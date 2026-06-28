#!/usr/bin/env python3
import time
import os
import glob

def force_all_rgb_on():
    paths = glob.glob("/sys/class/leds/input*::scrolllock/brightness")
    for led_path in paths:
        try:
            with open(led_path, "w") as f:
                f.write("1")
        except Exception:
            pass

# Pequena pausa para garantir o carregamento dos módulos USB pelo Kernel
time.sleep(2)

while True:
    force_all_rgb_on()
    time.sleep(0.01)
