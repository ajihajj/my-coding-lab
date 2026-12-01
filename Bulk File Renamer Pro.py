import os
import threading
import customtkinter as ctk
from tkinter import filedialog, messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class BulkFileRenamerPro:

    def __init__(self, root):
        self.root = root
        self.root.title("Bulk File Renamer Pro")
        self.root.geometry("900x500")

        self.folder_path = ""

        # ===== TITLE =====
        title = ctk.CTkLabel(
            root,
            text="Bulk File Renamer Pro",
            font=("Arial", 26, "bold")
        )
        title.pack(pady=20)

        # ===== TOP FRAME (ONLY BROWSE) =====
        top_frame = ctk.CTkFrame(root)
        top_frame.pack(fill="x", padx=20, pady=10)

        self.folder_label = ctk.CTkLabel(
            top_frame,
            text="No folder selected",
            width=600,
            anchor="w"
        )
        self.folder_label.pack(side="left", padx=10, pady=10)

        browse_btn = ctk.CTkButton(
            top_frame,
            text="Browse Folder",
            command=self.browse_folder
        )
        browse_btn.pack(side="right", padx=10)

        # ===== SETTINGS =====
        settings_frame = ctk.CTkFrame(root)
        settings_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(settings_frame, text="Prefix:").grid(row=0, column=0, padx=10, pady=10)
        self.prefix_entry = ctk.CTkEntry(settings_frame, width=200)
        self.prefix_entry.insert(0, "File")
        self.prefix_entry.grid(row=0, column=1, padx=10)

        ctk.CTkLabel(settings_frame, text="Start Number:").grid(row=1, column=0, padx=10, pady=10)
        self.start_entry = ctk.CTkEntry(settings_frame, width=100)
        self.start_entry.insert(0, "1")
        self.start_entry.grid(row=1, column=1, sticky="w", padx=10)

        self.lowercase_var = ctk.BooleanVar()
        self.remove_space_var = ctk.BooleanVar()

        ctk.CTkCheckBox(
            settings_frame,
            text="Lowercase",
            variable=self.lowercase_var
        ).grid(row=2, column=0, columnspan=2, sticky="w", padx=10)

        ctk.CTkCheckBox(
            settings_frame,
            text="Replace space with _",
            variable=self.remove_space_var
        ).grid(row=3, column=0, columnspan=2, sticky="w", padx=10)

        # ===== PROGRESS =====
        self.progress = ctk.CTkProgressBar(root)
        self.progress.pack(fill="x", padx=20, pady=20)
        self.progress.set(0)

        # ===== INFO =====
        self.info_label = ctk.CTkLabel(
            root,
            text="Select folder to auto rename files",
            font=("Arial", 14)
        )
        self.info_label.pack(pady=10)

    # ===== BROWSE =====
    def browse_folder(self):
        folder = filedialog.askdirectory()

        if folder:
            self.folder_path = folder
            self.folder_label.configure(text=folder)
            self.auto_rename()

    # ===== AUTO RENAME =====
    def auto_rename(self):
        if not self.folder_path:
            return

        thread = threading.Thread(target=self.rename_files)
        thread.start()

    # ===== RENAME =====
    def rename_files(self):

        try:
            prefix = self.prefix_entry.get()
            start_number = int(self.start_entry.get())
        except:
            messagebox.showerror("Error", "Invalid input")
            return

        files = [f for f in os.listdir(self.folder_path)
                 if os.path.isfile(os.path.join(self.folder_path, f))]

        total = len(files)
        counter = start_number

        for i, file in enumerate(files):

            old_path = os.path.join(self.folder_path, file)
            name, ext = os.path.splitext(file)

            new_name = f"{prefix}_{counter}{ext}"

            if self.lowercase_var.get():
                new_name = new_name.lower()

            if self.remove_space_var.get():
                new_name = new_name.replace(" ", "_")

            new_path = os.path.join(self.folder_path, new_name)

            try:
                os.rename(old_path, new_path)
            except Exception as e:
                print(e)

            counter += 1
            self.progress.set((i + 1) / total)

        messagebox.showinfo("Done", f"Renamed {total} files")
        self.progress.set(1)


# ===== MAIN =====
if __name__ == "__main__":
    root = TkinterDnD.Tk()
    root.iconbitmap("icon.ico")
    app = BulkFileRenamerPro(root)
    root.mainloop()
