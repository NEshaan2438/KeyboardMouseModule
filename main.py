from machine import Pin
import time

switchOutput = Pin(0, Pin.OUT)
switchInput = Pin(1, Pin.IN, Pin.PULL_DOWN)

switchOutput.value(1)

while True:
    print(switchInput.value() == 1)
    time.sleep(0.75)