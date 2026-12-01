import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import pandas as pd
import os

def browse_files():
    file_paths = filedialog.askopenfilenames(filetypes=[("Excel files", "*.xlsx"), ("CSV files", "*.csv")])
    if file_paths:
        entry_paths.delete("1.0", tk.END)
        for file_path in file_paths:
            entry_paths.insert(tk.END, file_path + "\n")

def merge_files():
    file_paths = entry_paths.get("1.0", tk.END).splitlines()
    if file_paths:
        output_file_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv"), ("Excel files", "*.xlsx")])
        if output_file_path:
            try:
                message_window = tk.Toplevel(root)
                message_window.configure(bg="black")
                message_window.title("Gabungkan File")
                message_text = tk.Text(message_window, bg="black", fg="white", width=50, height=10)
                message_text.pack()
                message_text.insert(tk.END, "Merging files...\n\n")

                dfs = []
                for file_path in file_paths:
                    lines = []
                    with open(file_path, 'r', encoding='utf-8') as file:
                        for line in file:
                            try:
                                lines.append(pd.read_csv(StringIO(line)))
                            except pd.errors.ParserError:
                                message_text.insert(tk.END, f"Skipping line in file: {os.path.basename(file_path)}\n")
                                message_text.see(tk.END)
                                message_text.update()
                                continue

                    df = pd.concat(lines, ignore_index=True)
                    dfs.append(df)

                    message_text.insert(tk.END, f"Reading file: {os.path.basename(file_path)}\n")
                    message_text.see(tk.END)
                    message_text.update()

                combined_df = pd.concat(dfs, ignore_index=True)
                if output_file_path.lower().endswith('.xlsx'):
                    combined_df.to_excel(output_file_path, index=False)
                else:
                    combined_df.to_csv(output_file_path, index=False)

                message_text.insert(tk.END, "\nMerge complete! File saved at:\n")
                message_text.insert(tk.END, output_file_path)
                message_text.see(tk.END)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to merge files: {str(e)}")
    else:
        messagebox.showerror("Error", "Silakan pilih setidaknya satu file terlebih dahulu!")





# Create GUI using Tkinter  
root = tk.Tk()
root.title("Gabungkan File Excel atau CSV")

frame = ttk.Frame(root, padding="10")
frame.grid(column=0, row=0, sticky=(tk.W, tk.E, tk.N, tk.S))

label_paths = ttk.Label(frame, text="Pilih File:")
label_paths.grid(column=0, row=0, sticky=tk.W)
entry_paths = tk.Text(frame, width=40, height=4)
entry_paths.grid(column=1, row=0, padx=(0, 5))

scrollbar = ttk.Scrollbar(frame, orient="vertical", command=entry_paths.yview)
scrollbar.grid(column=2, row=0, sticky=(tk.N, tk.S))
entry_paths.config(yscrollcommand=scrollbar.set)

button_browse = ttk.Button(frame, text="Browse", command=browse_files)
button_browse.grid(column=3, row=0)

button_merge = ttk.Button(frame, text="Gabungkan", command=merge_files)
button_merge.grid(column=1, row=1, pady=5)

root.mainloop()
