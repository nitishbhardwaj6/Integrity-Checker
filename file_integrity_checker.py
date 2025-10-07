import hashlib
import json
import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

RECORD_FILE = "hash_record.json"

# ----------------- Functions -----------------
def get_file_hash(file_path):
    """Compute SHA-256 hash of a file."""
    h = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(8192):
            h.update(chunk)
    return h.hexdigest()

def load_hash_record():
    if os.path.exists(RECORD_FILE):
        with open(RECORD_FILE, "r") as f:
            return json.load(f)
    return {}

def save_hash_record(records):
    with open(RECORD_FILE, "w") as f:
        json.dump(records, f, indent=2)

def scan_folder(folder_path, use_full_path=False):
    """Scan all files in folder recursively."""
    files_hash = {}
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)
            key = file_path if use_full_path else file
            try:
                files_hash[key] = get_file_hash(file_path)
            except Exception as e:
                print(f"Cannot read {file_path}: {e}")
    return files_hash

def compare_hashes(old_hashes, new_hashes):
    removed = [f for f in old_hashes if f not in new_hashes]
    added = [f for f in new_hashes if f not in old_hashes]
    modified = [f for f in new_hashes if f in old_hashes and old_hashes[f] != new_hashes[f]]
    unchanged = [f for f in new_hashes if f in old_hashes and old_hashes[f] == new_hashes[f]]
    return added, removed, modified, unchanged

def log_result(msg):
    text_area.configure(state='normal')
    text_area.insert(tk.END, msg + "\n")
    text_area.see(tk.END)
    text_area.configure(state='disabled')

# ----------------- Actions -----------------
def check_file():
    file_path = filedialog.askopenfilename(title="Select a file")
    if not file_path:
        return

    use_full_path = full_path_var.get()
    key = file_path if use_full_path else os.path.basename(file_path)
    old_records = load_hash_record()
    new_hash = get_file_hash(file_path)

    if key in old_records:
        if old_records[key] == new_hash:
            log_result(f"✅ '{key}' is unchanged")
        else:
            log_result(f"❌ '{key}' has been modified")
    else:
        old_records[key] = new_hash
        save_hash_record(old_records)
        log_result(f"📝 Baseline hash saved for '{key}'")

def check_folder():
    folder_path = filedialog.askdirectory(title="Select folder")
    if not folder_path:
        return

    use_full_path = full_path_var.get()
    old_records = load_hash_record()
    new_records = scan_folder(folder_path, use_full_path)
    added, removed, modified, unchanged = compare_hashes(old_records, new_records)

    summary = ""
    for f in added:
        summary += f"➕ Added: {f}\n"
    for f in removed:
        summary += f"➖ Removed: {f}\n"
    for f in modified:
        summary += f"❌ Modified: {f}\n"
    for f in unchanged:
        summary += f"✅ Unchanged: {f}\n"
    if not summary:
        summary = "✅ No files found or all hashes empty."

    log_result(summary)
    save_hash_record(new_records)

def reset_hashes():
    if messagebox.askyesno("Reset Hashes", "Are you sure you want to clear all saved hashes?"):
        if os.path.exists(RECORD_FILE):
            os.remove(RECORD_FILE)
        log_result("🗑️ All saved hashes cleared.")

# ----------------- GUI Setup -----------------
root = tk.Tk()
root.title("Advanced Integrity Checker")
root.geometry("700x500")

# Options frame
frame = tk.Frame(root)
frame.pack(pady=10)

file_btn = tk.Button(frame, text="Check Single File", width=20, command=check_file)
file_btn.grid(row=0, column=0, padx=5)

folder_btn = tk.Button(frame, text="Check Folder", width=20, command=check_folder)
folder_btn.grid(row=0, column=1, padx=5)

reset_btn = tk.Button(frame, text="Reset Hashes", width=20, command=reset_hashes)
reset_btn.grid(row=0, column=2, padx=5)

full_path_var = tk.BooleanVar()
full_path_check = tk.Checkbutton(root, text="Store Full Paths (for precise tracking)", variable=full_path_var)
full_path_check.pack(pady=5)

# Text area for logs
text_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, height=25, state='disabled')
text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

root.mainloop()
