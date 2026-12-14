import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path


def open_file():
    path = filedialog.askopenfilename(parent=root)

    if not path:
        return

    try:
        content = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        messagebox.showerror("Ошибка чтения", str(error))
        return

    text.delete("1.0", "end")
    text.insert("1.0", content)

    root.title(f"Просмотр файла — {Path(path).name}")
    status.set(f"Количество строк: {len(content.splitlines())}")


root = tk.Tk()
root.title("Просмотр файла")
root.geometry("720x450")

ttk.Button(root, text="Открыть файл", command=open_file).pack(pady=8)

status = tk.StringVar(value="Количество строк: 0")
ttk.Label(root, textvariable=status).pack(side="bottom", pady=8)

frame = ttk.Frame(root)
frame.pack(fill="both", expand=True, padx=8, pady=8)

text = tk.Text(frame, wrap="word")
scrollbar = ttk.Scrollbar(frame, orient="vertical", command=text.yview)

text.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side="right", fill="y")
text.pack(side="left", fill="both", expand=True)

root.mainloop()
