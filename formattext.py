import tkinter as tk
from tkinter import scrolledtext
from decimal import Decimal

def add_apostrophe_and_convert():
    # Ambil input dari kotak teks
    input_text = text_input.get("1.0", tk.END).strip().splitlines()
    
    modified_text = []
    for line in input_text:
        try:
            # Gunakan Decimal untuk konversi dengan presisi tinggi
            decimal_number = Decimal(line)
            
            # Konversi Decimal ke string tanpa notasi ilmiah
            converted_number = '{:f}'.format(decimal_number).replace('.', '')
            
            # Tambahkan apostrof di depan
            modified_text.append("'" + converted_number)
        except:
            # Jika bukan angka dalam format notasi ilmiah, tetap tampilkan apa adanya
            modified_text.append(line)
    
    # Tampilkan hasil yang dimodifikasi di kotak teks output
    text_output.delete("1.0", tk.END)
    text_output.insert(tk.END, "\n".join(modified_text))

# Buat jendela utama
root = tk.Tk()
root.title("Konversi Notasi Ilmiah dan Tambah Apostrof")

# Buat label dan kotak teks untuk input
label_input = tk.Label(root, text="Masukkan daftar angka atau teks (notasi ilmiah):")
label_input.pack()

text_input = scrolledtext.ScrolledText(root, width=40, height=10)
text_input.pack()

# Buat tombol untuk memproses input
process_button = tk.Button(root, text="Konversi dan Tambahkan Apostrof", command=add_apostrophe_and_convert)
process_button.pack()

# Buat label dan kotak teks untuk output
label_output = tk.Label(root, text="Hasil:")
label_output.pack()

text_output = scrolledtext.ScrolledText(root, width=40, height=10)
text_output.pack()

# Jalankan aplikasi
root.mainloop()
