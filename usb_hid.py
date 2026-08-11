# configs for 

import usys
import machine

# USB HID Keycode Lookup Dictionary
# Format: "key": (modifier, keycode)
# NEED TO CLEAN UP; kind of cleaned it up? it's better at least
# these mappings are ai generated because i don't feel like doing them by hand but they seem right
keyMap = {
    # Letters (lowercase)
    'a': (0x00, 0x04), 'b': (0x00, 0x05), 'c': (0x00, 0x06), 'd': (0x00, 0x07),
    'e': (0x00, 0x08), 'f': (0x00, 0x09), 'g': (0x00, 0x0A), 'h': (0x00, 0x0B),
    'i': (0x00, 0x0C), 'j': (0x00, 0x0D), 'k': (0x00, 0x0E), 'l': (0x00, 0x0F),
    'm': (0x00, 0x10), 'n': (0x00, 0x11), 'o': (0x00, 0x12), 'p': (0x00, 0x13),
    'q': (0x00, 0x14), 'r': (0x00, 0x15), 's': (0x00, 0x16), 't': (0x00, 0x17),
    'u': (0x00, 0x18), 'v': (0x00, 0x19), 'w': (0x00, 0x1A), 'x': (0x00, 0x1B),
    'y': (0x00, 0x1C), 'z': (0x00, 0x1D),

    # Letters (UPPERCASE - uses Shift modifier 0x02)
    'A': (0x02, 0x04), 'B': (0x02, 0x05), 'C': (0x02, 0x06), 'D': (0x02, 0x07),
    'E': (0x02, 0x08), 'F': (0x02, 0x09), 'G': (0x02, 0x0A), 'H': (0x02, 0x0B),
    'I': (0x02, 0x0C), 'J': (0x02, 0x0D), 'K': (0x02, 0x0E), 'L': (0x02, 0x0F),
    'M': (0x02, 0x10), 'N': (0x02, 0x11), 'O': (0x02, 0x12), 'P': (0x02, 0x13),
    'Q': (0x02, 0x14), 'R': (0x02, 0x15), 'S': (0x02, 0x16), 'T': (0x02, 0x17),
    'U': (0x02, 0x18), 'V': (0x02, 0x19), 'W': (0x02, 0x1A), 'X': (0x02, 0x1B),
    'Y': (0x02, 0x1C), 'Z': (0x02, 0x1D),

    # Numbers
    '1': (0x00, 0x1E), '2': (0x00, 0x1F), '3': (0x00, 0x20), '4': (0x00, 0x21),
    '5': (0x00, 0x22), '6': (0x00, 0x23), '7': (0x00, 0x24), '8': (0x00, 0x25),
    '9': (0x00, 0x26), '0': (0x00, 0x27),

    # Controls & Whitespace
    'SPACE': (0x00, 0x2C),
    ' ': (0x00, 0x2C),
    'TAB': (0x00, 0x2B),
    'ENTER': (0x00, 0x28),
    'ESC': (0x00, 0x29),
    'BACKSPACE': (0x00, 0x2A),

    # Common Symbols
    '!': (0x02, 0x1E), '@': (0x02, 0x1F), '#': (0x02, 0x20), '$': (0x02, 0x21),
    '%': (0x02, 0x22), '^': (0x02, 0x23), '&': (0x02, 0x24), '*': (0x02, 0x25),
    '(': (0x02, 0x26), ')': (0x02, 0x27), '-': (0x00, 0x2D), '_': (0x02, 0x2D),
    '=': (0x00, 0x2E), '+': (0x02, 0x2E), '.': (0x00, 0x37), ',': (0x00, 0x36),

    # Function Keys (modifier=0x00, keycode)
    'F1': (0x00, 0x3A), 'F2': (0x00, 0x3B), 'F3': (0x00, 0x3C),
    'F4': (0x00, 0x3D), 'F5': (0x00, 0x3E), 'F6': (0x00, 0x3F),
    'F7': (0x00, 0x40), 'F8': (0x00, 0x41), 'F9': (0x00, 0x42),
    'F10': (0x00, 0x43), 'F11': (0x00, 0x44), 'F12': (0x00, 0x45),

    # Navigation Keys
    'UP': (0x00, 0x52), 'DOWN': (0x00, 0x51),
    'LEFT': (0x00, 0x50), 'RIGHT': (0x00, 0x4F),
    'HOME': (0x00, 0x4A), 'END': (0x00, 0x4D),
    'PGUP': (0x00, 0x4B), 'PGDN': (0x00, 0x4E),
    'DELETE': (0x00, 0x4C), 'INSERT': (0x00, 0x49),
}

# Modifiers-only Key Map
modifierKeyMap = {
    # Modifiers (stored as standalone constants for easy bitwise math)
    'LCTRL': 0x01, 'LSHIFT': 0x02, 'LALT': 0x04, 'LGUI': 0x08,
    'RCTRL': 0x10, 'RSHIFT': 0x20, 'RALT': 0x40, 'RGUI': 0x80,
    
    # Aliases for cross-platform clarity
    'CMD': 0x08,      # macOS Command key (same as LGUI)
    'WIN': 0x08,      # Windows key (same as LGUI)
    'OPTION': 0x04,   # macOS Option key (same as LALT)
}

class USBKeyboard:
    def sendKey(self, modifier, keycode):
        # 8-byte report structure:
        # [Modifiers, Reserved, Key1, Key2, Key3, Key4, Key5, Key6]
        # currently uses 1 key at a time, may bundle for later once 1 key works
        report = bytes([modifier, 0x00, keycode, 0x00, 0x00, 0x00, 0x00, 0x00])
        usys.stdout.buffer.write(report)
        usys.stdout.buffer.flush()
        
        # release all keys
        releaseReport = bytes(8)
        usys.stdout.buffer.write(releaseReport)
        usys.stdout.buffer.flush()

    # takes a regular string and converts it to individual keyboard inputs
    def sendString(self, string):
        for char in string:
            if char in keyMap:
                stringMod, keycode = keyMap[char]
                self.sendKey(stringMod, keycode)
            else:
                print("'" + char + "' key not found.")
                return

    # accepts an array of strings for each mod's key in modifierKeyMap
    def sendShortcut(self, modifierKeys, extraKey):
        totalModifiers = 0x00
        for shortcutMod in modifierKeys:
            if shortcutMod in modifierKeyMap:
                totalModifiers |= modifierKeyMap[shortcutMod]
            else:
                print("'" + shortcutMod + "' key not found.")
                return
        if extraKey in keyMap:
            self.sendKey(totalModifiers, keyMap[extraKey])
        else:
            print("'" + shortcutMod + "' key not found.")
            return





class USBMouse:
    def move(self, x, y, buttons=0):
        # moves the mouse by relative (x, y) coordinates (-127 to 127)
        # 3-byte Mouse HID report structure: [Buttons, Delta X, Delta Y]
        # ensure values stay in signed byte limits (-128 to 127)
        xByte = x & 0xFF
        yByte = y & 0xFF
        report = bytes([buttons, xByte, yByte])
        
        usys.stdout.buffer.write(report)
        usys.stdout.buffer.flush()