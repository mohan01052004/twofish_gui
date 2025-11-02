import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from twofish import Twofish

def prepare_key(key):
    """Pad or truncate key to 16 bytes."""
    if len(key) < 16:
        return key + b'\x00' * (16 - len(key))
    else:
        return key[:16]

def encrypt_text(text, key):
    tf = Twofish(prepare_key(key))
    data = text.encode('utf-8')
    while len(data) % 16 != 0:
        data += b' '
    encrypted = b''.join(tf.encrypt(data[i:i+16]) for i in range(0, len(data), 16))
    return encrypted.hex()

def decrypt_text(ciphertext, key):
    tf = Twofish(prepare_key(key))
    data = bytes.fromhex(ciphertext)
    decrypted = b''.join(tf.decrypt(data[i:i+16]) for i in range(0, len(data), 16))
    return decrypted.decode('utf-8').rstrip()

def encrypt_file(filename, key):
    if not filename:
        return
    try:
        with open(filename, 'rb') as f:
            data = f.read()
        tf = Twofish(prepare_key(key))
        while len(data) % 16 != 0:
            data += b' '
        encrypted = b''.join(tf.encrypt(data[i:i+16]) for i in range(0, len(data), 16))
        with open(filename + '.enc', 'wb') as f:
            f.write(encrypted)
        messagebox.showinfo("Success", f"File encrypted successfully!\nSaved as: {filename + '.enc'}")
    except FileNotFoundError:
        messagebox.showerror("Error", "File not found!")
    except Exception as e:
        messagebox.showerror("Error", f"Encryption failed: {str(e)}")

def decrypt_file(filename, key):
    if not filename:
        return
    try:
        with open(filename, 'rb') as f:
            data = f.read()
        tf = Twofish(prepare_key(key))
        decrypted = b''.join(tf.decrypt(data[i:i+16]) for i in range(0, len(data), 16))
        # Remove padding (trailing spaces)
        decrypted = decrypted.rstrip()
        out_file = filename.replace('.enc', '_decrypted')
        if out_file == filename:
            out_file = filename + '_decrypted'
        with open(out_file, 'wb') as f:
            f.write(decrypted)
        messagebox.showinfo("Success", f"File decrypted successfully!\nSaved as: {out_file}")
    except FileNotFoundError:
        messagebox.showerror("Error", "File not found!")
    except Exception as e:
        messagebox.showerror("Error", f"Decryption failed: {str(e)}")

def run_gui():
    root = tk.Tk()
    root.title("Twofish Encryption / Decryption Tool")
    root.geometry("600x650")
    root.configure(bg='#f0f0f0')

    # Header
    header_frame = tk.Frame(root, bg='#2c3e50', height=60)
    header_frame.pack(fill="x")
    header_frame.pack_propagate(False)
    
    title = tk.Label(header_frame, text="🔐 Twofish Encryption / Decryption", 
                     font=("Arial", 18, "bold"), bg='#2c3e50', fg='white')
    title.pack(pady=15)

    # Main container with notebook for tabs
    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)

    # Tab 1: Text Encryption/Decryption
    text_tab = tk.Frame(notebook, bg='#f0f0f0')
    notebook.add(text_tab, text="📝 Text")

    # Tab 2: File Encryption/Decryption
    file_tab = tk.Frame(notebook, bg='#f0f0f0')
    notebook.add(file_tab, text="📁 Files")

    # ========== TEXT TAB ==========
    # Key section
    key_frame_text = tk.LabelFrame(text_tab, text="🔑 Encryption Key", 
                                    font=("Arial", 11, "bold"), bg='#f0f0f0', padx=15, pady=10)
    key_frame_text.pack(fill="x", padx=15, pady=10)

    key_entry_text = tk.Entry(key_frame_text, show="*", width=50, font=("Arial", 10))
    key_entry_text.pack(side="left", padx=5, pady=5)

    def toggle_key_text():
        if key_entry_text['show'] == '*':
            key_entry_text['show'] = ''
            toggle_key_btn_text['text'] = '👁️'
        else:
            key_entry_text['show'] = '*'
            toggle_key_btn_text['text'] = '👁️‍🗨️'
    
    toggle_key_btn_text = tk.Button(key_frame_text, text="👁️‍🗨️", command=toggle_key_text, width=3)
    toggle_key_btn_text.pack(side="left", padx=5)

    # Input/Output section
    io_frame_text = tk.Frame(text_tab, bg='#f0f0f0')
    io_frame_text.pack(fill="both", expand=True, padx=15, pady=10)

    # Input section
    input_frame = tk.LabelFrame(io_frame_text, text="📥 Input Text", 
                                font=("Arial", 10, "bold"), bg='#f0f0f0', padx=10, pady=10)
    input_frame.pack(fill="both", expand=True, side="left", padx=5)

    text_entry = tk.Text(input_frame, height=12, width=30, font=("Consolas", 9), wrap="word")
    text_entry.pack(fill="both", expand=True, padx=5, pady=5)

    # Output section
    output_frame = tk.LabelFrame(io_frame_text, text="📤 Output Text", 
                                 font=("Arial", 10, "bold"), bg='#f0f0f0', padx=10, pady=10)
    output_frame.pack(fill="both", expand=True, side="right", padx=5)

    output_entry = tk.Text(output_frame, height=12, width=30, font=("Consolas", 9), wrap="word")
    output_entry.pack(fill="both", expand=True, padx=5, pady=5)

    # Buttons for text tab
    button_frame_text = tk.Frame(text_tab, bg='#f0f0f0')
    button_frame_text.pack(pady=15)

    def do_encrypt_text():
        key = key_entry_text.get().encode()
        if not key:
            messagebox.showerror("Error", "Please enter a key!")
            return
        text = text_entry.get("1.0", tk.END).strip()
        if not text:
            messagebox.showerror("Error", "No text to encrypt!")
            return
        try:
            encrypted = encrypt_text(text, key)
            output_entry.delete("1.0", tk.END)
            output_entry.insert(tk.END, encrypted)
            messagebox.showinfo("Success", "Text encrypted successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")

    def do_decrypt_text():
        key = key_entry_text.get().encode()
        if not key:
            messagebox.showerror("Error", "Please enter a key!")
            return
        ciphertext = text_entry.get("1.0", tk.END).strip()
        if not ciphertext:
            messagebox.showerror("Error", "No encrypted text to decrypt!")
            return
        try:
            decrypted = decrypt_text(ciphertext, key)
            output_entry.delete("1.0", tk.END)
            output_entry.insert(tk.END, decrypted)
            messagebox.showinfo("Success", "Text decrypted successfully!")
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid hex format: {str(e)}\nPlease enter valid hexadecimal text.")
        except UnicodeDecodeError:
            messagebox.showerror("Error", "Decryption failed! The key might be incorrect or the data is corrupted.")
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")

    encrypt_btn_text = tk.Button(button_frame_text, text="🔒 Encrypt", command=do_encrypt_text,
                                 bg='#3498db', fg='white', font=("Arial", 11, "bold"), 
                                 padx=25, pady=8, width=15)
    encrypt_btn_text.pack(side="left", padx=10)

    decrypt_btn_text = tk.Button(button_frame_text, text="🔓 Decrypt", command=do_decrypt_text,
                                 bg='#27ae60', fg='white', font=("Arial", 11, "bold"), 
                                 padx=25, pady=8, width=15)
    decrypt_btn_text.pack(side="left", padx=10)

    clear_btn_text = tk.Button(button_frame_text, text="🗑️ Clear All", 
                                command=lambda: (text_entry.delete("1.0", tk.END), 
                                               output_entry.delete("1.0", tk.END)),
                                bg='#e74c3c', fg='white', font=("Arial", 10), 
                                padx=20, pady=8, width=15)
    clear_btn_text.pack(side="left", padx=10)

    # ========== FILE TAB ==========
    # Key section for file tab
    key_frame_file = tk.LabelFrame(file_tab, text="🔑 Encryption Key", 
                                    font=("Arial", 11, "bold"), bg='#f0f0f0', padx=15, pady=10)
    key_frame_file.pack(fill="x", padx=15, pady=10)

    key_entry_file = tk.Entry(key_frame_file, show="*", width=50, font=("Arial", 10))
    key_entry_file.pack(side="left", padx=5, pady=5)

    def toggle_key_file():
        if key_entry_file['show'] == '*':
            key_entry_file['show'] = ''
            toggle_key_btn_file['text'] = '👁️'
        else:
            key_entry_file['show'] = '*'
            toggle_key_btn_file['text'] = '👁️‍🗨️'
    
    toggle_key_btn_file = tk.Button(key_frame_file, text="👁️‍🗨️", command=toggle_key_file, width=3)
    toggle_key_btn_file.pack(side="left", padx=5)

    # File operations section
    file_ops_frame = tk.LabelFrame(file_tab, text="📁 File Operations", 
                                    font=("Arial", 11, "bold"), bg='#f0f0f0', padx=15, pady=20)
    file_ops_frame.pack(fill="both", expand=True, padx=15, pady=15)

    def do_encrypt_file():
        key = key_entry_file.get().encode()
        if not key:
            messagebox.showerror("Error", "Please enter a key!")
            return
        filename = filedialog.askopenfilename(
            title="Select file to encrypt",
            filetypes=[("All files", "*.*")]
        )
        if filename:
            encrypt_file(filename, key)

    def do_decrypt_file():
        key = key_entry_file.get().encode()
        if not key:
            messagebox.showerror("Error", "Please enter a key!")
            return
        filename = filedialog.askopenfilename(
            title="Select encrypted file to decrypt",
            filetypes=[("Encrypted files", "*.enc"), ("All files", "*.*")]
        )
        if filename:
            decrypt_file(filename, key)

    encrypt_file_btn = tk.Button(file_ops_frame, text="🔒 Encrypt File", command=do_encrypt_file,
                                  bg='#3498db', fg='white', font=("Arial", 12, "bold"), 
                                  padx=30, pady=15, width=25)
    encrypt_file_btn.pack(pady=20)

    decrypt_file_btn = tk.Button(file_ops_frame, text="🔓 Decrypt File", command=do_decrypt_file,
                                  bg='#27ae60', fg='white', font=("Arial", 12, "bold"), 
                                  padx=30, pady=15, width=25)
    decrypt_file_btn.pack(pady=20)

    # Instructions
    info_frame = tk.Frame(file_tab, bg='#ecf0f1', relief="solid", borderwidth=1)
    info_frame.pack(fill="x", padx=15, pady=10)

    info_label = tk.Label(info_frame, 
                          text="💡 Tip: Encrypted files will be saved with .enc extension.\n"
                               "Decrypted files will be saved with _decrypted suffix.",
                          font=("Arial", 9), bg='#ecf0f1', fg='#7f8c8d', justify="left")
    info_label.pack(pady=10)

    # Status bar
    status_bar = tk.Label(root, text="Ready | Both encryption and decryption available", 
                          bg='#ecf0f1', anchor="w", padx=10, pady=5, font=("Arial", 9))
    status_bar.pack(side="bottom", fill="x")

    root.mainloop()

if __name__ == "__main__":
    run_gui()
