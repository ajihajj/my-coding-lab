import os
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import win32api

def get_drives():
    drives = [drive for drive in win32api.GetLogicalDriveStrings().split('\000') if drive]
    return drives

def get_files_in_directory(directory):
    files_list = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                file_size = os.path.getsize(file_path)
                files_list.append((file_path, file_size))
            except (FileNotFoundError, PermissionError) as e:
                print(f"Error accessing {file_path}: {e}")
    return files_list

def display_files(files):
    for i, (file_path, file_size) in enumerate(files):
        tree.insert("", "end", values=(i+1, file_path, file_size / (1024*1024)))

def delete_temp_files():
    temp_directories = [
        os.getenv('TEMP'),
        os.path.join(os.getenv('SystemRoot'), 'Temp'),
        os.path.join(os.getenv('UserProfile'), 'AppData', 'Local', 'Temp')
    ]
    deleted_files = 0
    for temp_dir in temp_directories:
        if os.path.exists(temp_dir):
            for root, dirs, files in os.walk(temp_dir):
                for file in files:
                    try:
                        file_path = os.path.join(root, file)
                        os.remove(file_path)
                        deleted_files += 1
                    except Exception as e:
                        print(f"Could not delete {file}: {e}")
    
    messagebox.showinfo("Information", f"Deleted {deleted_files} temporary files.")
    refresh_file_list()

def refresh_file_list():
    for item in tree.get_children():
        tree.delete(item)
    drive = drive_combobox.get()
    files = get_files_in_directory(drive)
    files.sort(key=lambda x: x[1], reverse=True)  # Sort by file size in descending order
    display_files(files[:50])  # Display top 50 largest files

root = tk.Tk()
root.title("SSD Cleaner")

frame = ttk.Frame(root, padding="10")
frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

drive_label = ttk.Label(frame, text="Drive:")
drive_label.grid(row=0, column=0, sticky=tk.W)

drive_combobox = ttk.Combobox(frame, values=get_drives())
drive_combobox.grid(row=0, column=1, sticky=(tk.W, tk.E))
drive_combobox.current(0)

search_button = ttk.Button(frame, text="Search Files", command=refresh_file_list)
search_button.grid(row=0, column=2, sticky=tk.W)

delete_button = ttk.Button(frame, text="Delete Temp Files", command=delete_temp_files)
delete_button.grid(row=0, column=3, sticky=tk.W)

columns = ("No", "File Path", "Size (MB)")
tree = ttk.Treeview(frame, columns=columns, show="headings")
tree.heading("No", text="No")
tree.heading("File Path", text="File Path")
tree.heading("Size (MB)", text="Size (MB)")
tree.grid(row=1, column=0, columnspan=4, sticky=(tk.W, tk.E, tk.N, tk.S))

scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=tree.yview)
tree.configure(yscroll=scrollbar.set)
scrollbar.grid(row=1, column=4, sticky=(tk.N, tk.S))

root.mainloop()
