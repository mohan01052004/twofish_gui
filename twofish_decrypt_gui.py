import tkinter as tk
from tkinter import filedialog, messagebox
from twofish import Twofish

def prepare_key(key):
    """Pad or truncate key to 16 bytes."""
    if len(key) < 16:
        return key + b'\x00' * (16 - len(key))
    else:
        return key[:16]

def decrypt_text(ciphertext, key):
    """Decrypt hex-encoded ciphertext to plaintext."""
    tf = Twofish(prepare_key(key))
    data = bytes.fromhex(ciphertext)
    decrypted = b''.join(tf.decrypt(data[i:i+16]) for i in range(0, len(data), 16))
    return decrypted.decode('utf-8').rstrip()

def decrypt_file(filename, key):
    """Decrypt an encrypted file."""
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
        if out_file == filename:  # If .enc not found, add _decrypted suffix
            out_file = filename + '_decrypted'
        with open(out_file, 'wb') as f:
            f.write(decrypted)
        messagebox.showinfo("Success", f"File decrypted and saved as:\n{out_file}")
    except FileNotFoundError:
        messagebox.showerror("Error", "File not found!")
    except ValueError as e:
        messagebox.showerror("Error", f"Invalid file format: {str(e)}")
    except Exception as e:
        messagebox.showerror("Error", f"Decryption failed: {str(e)}")

def run_decrypt_gui():
    root = tk.Tk()
    root.title("Twofish Decryptor")
    root.geometry("450x500")
    root.configure(bg='#f0f0f0')

    # Header
    header = tk.Label(root, text="Twofish Decryptor", font=("Arial", 16, "bold"), bg='#f0f0f0', fg='#2c3e50')
    header.pack(pady=15)

    # Key section
    key_frame = tk.Frame(root, bg='#f0f0f0')
    key_frame.pack(pady=10)
    
    tk.Label(key_frame, text="Enter Decryption Key:", font=("Arial", 10, "bold"), bg='#f0f0f0').pack(pady=5)
    key_entry = tk.Entry(key_frame, show="*", width=45, font=("Arial", 10))
    key_entry.pack(pady=5)
    
    # Show/Hide key button
    def toggle_key_visibility():
        if key_entry['show'] == '*':
            key_entry['show'] = ''
            toggle_btn['text'] = 'Hide Key'
        else:
            key_entry['show'] = '*'
            toggle_btn['text'] = 'Show Key'
    
    toggle_btn = tk.Button(key_frame, text="Show Key", command=toggle_key_visibility, font=("Arial", 8))
    toggle_btn.pack(pady=2)

    # Text decryption section
    text_frame = tk.LabelFrame(root, text="Text Decryption", font=("Arial", 10, "bold"), bg='#f0f0f0', padx=10, pady=10)
    text_frame.pack(pady=10, padx=20, fill="both", expand=True)
    
    tk.Label(text_frame, text="Enter Encrypted Text (hex):", bg='#f0f0f0').pack(pady=5, anchor="w")
    text_entry = tk.Text(text_frame, height=8, width=50, font=("Consolas", 9))
    text_entry.pack(pady=5, fill="both", expand=True)
    
    def do_decrypt_text():
        key = key_entry.get().encode()
        if not key:
            messagebox.showerror("Error", "Please enter a decryption key!")
            return
        ciphertext = text_entry.get("1.0", tk.END).strip()
        if not ciphertext:
            messagebox.showerror("Error", "No encrypted text to decrypt!")
            return
        try:
            decrypted = decrypt_text(ciphertext, key)
            text_entry.delete("1.0", tk.END)
            text_entry.insert(tk.END, decrypted)
            messagebox.showinfo("Success", "Text decrypted successfully!")
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid hex format: {str(e)}\nPlease enter valid hexadecimal text.")
        except UnicodeDecodeError:
            messagebox.showerror("Error", "Decryption failed! The key might be incorrect or the data is corrupted.")
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
    
    decrypt_text_btn = tk.Button(text_frame, text="Decrypt Text", command=do_decrypt_text, 
                                 bg='#3498db', fg='white', font=("Arial", 10, "bold"), padx=20, pady=5)
    decrypt_text_btn.pack(pady=10)

    # File decryption section
    file_frame = tk.LabelFrame(root, text="File Decryption", font=("Arial", 10, "bold"), bg='#f0f0f0', padx=10, pady=10)
    file_frame.pack(pady=10, padx=20, fill="x")
    
    def do_decrypt_file():
        key = key_entry.get().encode()
        if not key:
            messagebox.showerror("Error", "Please enter a decryption key!")
            return
        filename = filedialog.askopenfilename(
            title="Select encrypted file to decrypt",
            filetypes=[("Encrypted files", "*.enc"), ("All files", "*.*")]
        )
        if filename:
            decrypt_file(filename, key)
    
    decrypt_file_btn = tk.Button(file_frame, text="Select File to Decrypt", command=do_decrypt_file,
                                  bg='#27ae60', fg='white', font=("Arial", 10, "bold"), padx=20, pady=5)
    decrypt_file_btn.pack(pady=10)

    # Status bar
    status_bar = tk.Label(root, text="Ready to decrypt", bg='#ecf0f1', anchor="w", padx=10, pady=5)
    status_bar.pack(side="bottom", fill="x")

    root.mainloop()

if __name__ == "__main__":
    run_decrypt_gui()


