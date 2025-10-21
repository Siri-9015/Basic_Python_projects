import json
import os
import tkinter as tk
from tkinter import ttk, messagebox

DATA_FILE = "skills.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def refresh_table():
    
    for item in tree.get_children():
        tree.delete(item)
    for skill in skills:
        tree.insert("", tk.END, values=(skill["name"], skill["category"], skill["level"], f"{skill['progress']}%"))

def add_skill():
    name = name_var.get().strip()
    category = category_var.get().strip()
    level = level_var.get().strip()
    progress = progress_var.get().strip()

    if not (name and category and level and progress):
        messagebox.showwarning("Input Error", "All fields are required!")
        return
    try:
        progress = int(progress)
    except ValueError:
        messagebox.showerror("Error", "Progress must be a number!")
        return

    new_skill = {
        "name": name,
        "category": category,
        "level": level,
        "progress": progress
    }
    skills.append(new_skill)
    save_data(skills)
    refresh_table()
    clear_inputs()
    messagebox.showinfo("Success", f"Skill '{name}' added successfully!")

def update_skill():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Selection Error", "Please select a skill to update.")
        return

    name = name_var.get().strip()
    category = category_var.get().strip()
    level = level_var.get().strip()
    progress = progress_var.get().strip()

    if not (name and category and level and progress):
        messagebox.showwarning("Input Error", "All fields are required!")
        return
    try:
        progress = int(progress)
    except ValueError:
        messagebox.showerror("Error", "Progress must be a number!")
        return

    idx = tree.index(selected[0])
    skills[idx] = {"name": name, "category": category, "level": level, "progress": progress}
    save_data(skills)
    refresh_table()
    clear_inputs()
    messagebox.showinfo("Updated", "Skill updated successfully!")

def delete_skill():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Selection Error", "Please select a skill to delete.")
        return

    idx = tree.index(selected[0])
    name = skills[idx]["name"]

    confirm = messagebox.askyesno("Confirm Delete", f"Delete '{name}'?")
    if confirm:
        del skills[idx]
        save_data(skills)
        refresh_table()
        clear_inputs()
        messagebox.showinfo("Deleted", f"'{name}' deleted successfully!")

def clear_inputs():
    name_var.set("")
    category_var.set("")
    level_var.set("")
    progress_var.set("")

def on_select(event):
    selected = tree.selection()
    if not selected:
        return
    idx = tree.index(selected[0])
    skill = skills[idx]
    name_var.set(skill["name"])
    category_var.set(skill["category"])
    level_var.set(skill["level"])
    progress_var.set(skill["progress"])

def filter_skills():
    category_filter = filter_var.get().strip().lower()
    for item in tree.get_children():
        tree.delete(item)
    for skill in skills:
        if category_filter in skill["category"].lower() or category_filter == "":
            tree.insert("", tk.END, values=(skill["name"], skill["category"], skill["level"], f"{skill['progress']}%"))


root = tk.Tk()
root.title("SkillForge – Personal Skill Growth Tracker")
root.geometry("700x500")
root.resizable(False, False)

name_var = tk.StringVar()
category_var = tk.StringVar()
level_var = tk.StringVar()
progress_var = tk.StringVar()
filter_var = tk.StringVar()

skills = load_data()

tk.Label(root, text="SkillForge – Personal Skill Growth Tracker", font=("Helvetica", 16, "bold"), fg="#2E86C1").pack(pady=10)


frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Skill Name:").grid(row=0, column=0, padx=5, pady=5)
tk.Entry(frame, textvariable=name_var).grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame, text="Category:").grid(row=0, column=2, padx=5, pady=5)
tk.Entry(frame, textvariable=category_var).grid(row=0, column=3, padx=5, pady=5)

tk.Label(frame, text="Level:").grid(row=1, column=0, padx=5, pady=5)
ttk.Combobox(frame, textvariable=level_var, values=["Beginner", "Intermediate", "Advanced"], width=17).grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame, text="Progress (%):").grid(row=1, column=2, padx=5, pady=5)
tk.Entry(frame, textvariable=progress_var).grid(row=1, column=3, padx=5, pady=5)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add Skill", command=add_skill, bg="#27AE60", fg="white", width=15).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Update Skill", command=update_skill, bg="#2980B9", fg="white", width=15).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Delete Skill", command=delete_skill, bg="#C0392B", fg="white", width=15).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Clear", command=clear_inputs, bg="#7D3C98", fg="white", width=15).grid(row=0, column=3, padx=5)

filter_frame = tk.Frame(root)
filter_frame.pack(pady=5)
tk.Label(filter_frame, text="Filter by Category:").pack(side=tk.LEFT, padx=5)
tk.Entry(filter_frame, textvariable=filter_var, width=20).pack(side=tk.LEFT)
tk.Button(filter_frame, text="Apply Filter", command=filter_skills, bg="#F39C12", fg="white").pack(side=tk.LEFT, padx=5)

cols = ("Skill Name", "Category", "Level", "Progress")
tree = ttk.Treeview(root, columns=cols, show="headings", height=10)
for col in cols:
    tree.heading(col, text=col)
    tree.column(col, width=150)
tree.pack(pady=10)

tree.bind("<<TreeviewSelect>>", on_select)

refresh_table()
root.mainloop()