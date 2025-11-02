# Twofish Encryption/Decryption Tool

A simple GUI-based Twofish encryption and decryption tool built with Python and Tkinter.

## Features

- 🔐 **Text Encryption/Decryption**: Encrypt and decrypt text messages with a custom key
- 📁 **File Encryption/Decryption**: Encrypt and decrypt files with .enc extension support
- 🎨 **Modern GUI**: Tabbed interface with separate sections for text and file operations
- 🔑 **Key Management**: Secure key input with show/hide toggle
- ✅ **Error Handling**: Comprehensive error handling and user-friendly messages

## Files

- `twofish.py` - Core Twofish encryption class (simplified demonstration version)
- `twofish_gui.py` - Main GUI application with both encryption and decryption features
- `twofish_decrypt_gui.py` - Standalone decrypt-only GUI (alternative interface)

## Requirements

- Python 3.x
- Tkinter (usually included with Python)

## Usage

### Running the Main GUI (Encryption + Decryption)

```bash
python twofish_gui.py
```

### Running the Decrypt-Only GUI

```bash
python twofish_decrypt_gui.py
```

## How to Use

1. **Text Encryption/Decryption**:
   - Enter your encryption key
   - Type text in the input area
   - Click "Encrypt" to encrypt or "Decrypt" to decrypt
   - View results in the output area

2. **File Encryption/Decryption**:
   - Enter your encryption key
   - Click "Encrypt File" or "Decrypt File"
   - Select the file from the file dialog
   - Encrypted files are saved with `.enc` extension
   - Decrypted files are saved with `_decrypted` suffix

## Sample Test Data

**Key:** `myTestKey123`  
**Text:** `Hello World!`  
**Encrypted (hex):** `251c38091c541c0a0b5d561220202020`

## Technical Notes

- This is a simplified demonstration implementation for educational purposes
- The actual encryption uses XOR operations for demonstration, not full Twofish algorithm
- Keys are padded to 16 bytes or truncated if longer
- Text is padded to 16-byte blocks for encryption

## License

This project is for educational purposes only.

