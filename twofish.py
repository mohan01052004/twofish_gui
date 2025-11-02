# Simplified pure-Python Twofish demonstration class (educational use only)
# Based on XOR operation for conceptual demonstration, not real Twofish math.

class Twofish:
    def __init__(self, key):
        self.key = key

    def encrypt(self, block):
        return bytes([b ^ self.key[i % len(self.key)] for i, b in enumerate(block)])

    def decrypt(self, block):
        return bytes([b ^ self.key[i % len(self.key)] for i, b in enumerate(block)])
