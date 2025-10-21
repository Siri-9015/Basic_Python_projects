import json
import os
import tkinter as tk
from tkinter import ttk, messagebox

DATA_FILE = "safedrive_data.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def refresh_table():
    for row in tree.get_children():
        tree.delete(row)
    data = load_data()
    for i, trip in enumerate(data, start=1):
        tree.insert("", "end", values=(i, trip["date"], trip["distance"], trip["speed"], trip["score"]))

def add_trip():
    date = entry_date.get().strip()
    distance = entry_distance.get().strip()
    speed = entry_speed.get().strip()
    score = entry_score.get().strip()

    if not date or not distance or not speed or not score:
        messagebox.showwarning("Input Error", "Please fill all fields.")
        return

    try:
        distance = float(distance)
        speed = float(speed)
        score = int(score)
    except ValueError:
        messagebox.showwarning("Input Error", "Enter valid numbers for distance, speed, and score.")
        return

    new_trip = {
        "date": date,
        "distance": distance,
        "speed": speed,
        "score": score
    }

    data = load_data()
    data.append(new_trip)
    save_data(data)
    refresh_table()
    clear_fields()
    messagebox.showinfo("Success", "Trip added successfully!")

def update_trip():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Selection Error", "Please select a record to update.")
        return

    index = tree.index(selected)
    data = load_data()

    date = entry_date.get().strip()
    distance = entry_distance.get().strip()
    speed = entry_speed.get().strip()
    score = entry_score.get().strip()

    if not date or not distance or not speed or not score:
        messagebox.showwarning("Input Error", "Please fill all fields.")
        return

    try:
        distance = float(distance)
        speed = float(speed)
        score = int(score)
    except ValueError:
        messagebox.showwarning("Input Error", "Invalid number format.")
        return

    updated_trip = {
        "date": date,
        "distance": distance,
        "speed": speed,
        "score": score
    }

    data[index] = updated_trip
    save_data(data)
    refresh_table()
    clear_fields()
    messagebox.showinfo("Updated", "Trip updated successfully!")

def delete_trip():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Selection Error", "Please select a record to delete.")
        return

    confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this trip?")
    if not confirm:
        return

    index = tree.index(selected)
    data = load_data()
    del data[index]
    save_data(data)
    refresh_table()
    clear_fields()
    messagebox.showinfo("Deleted", "Trip deleted successfully!")

def show_summary():
    data = load_data()
    if not data:
        messagebox.showinfo("Summary", "No trip data available.")
        return

    total_distance = sum(t["distance"] for t in data)
    avg_speed = sum(t["speed"] for t in data) / len(data)
    avg_score = sum(t["score"] for t in data) / len(data)

    summary_text = (
        f"🚗 SafeDrive Summary 🚗\n\n"
        f"Total Trips: {len(data)}\n"
        f"Total Distance: {total_distance:.2f} km\n"
        f"Average Speed: {avg_speed:.2f} km/h\n"
        f"Average Safety Score: {avg_score:.1f}/100\n"
    )

    messagebox.showinfo("Driving Summary", summary_text)

def clear_fields():
    entry_date.delete(0, tk.END)
    entry_distance.delete(0, tk.END)
    entry_speed.delete(0, tk.END)
    entry_score.delete(0, tk.END)

def on_row_select(event):
    selected = tree.focus()
    if not selected:
        return
    values = tree.item(selected, "values")
    if values:
        entry_date.delete(0, tk.END)
        entry_distance.delete(0, tk.END)
        entry_speed.delete(0, tk.END)
        entry_score.delete(0, tk.END)
        entry_date.insert(0, values[1])
        entry_distance.insert(0, values[2])
        entry_speed.insert(0, values[3])
        entry_score.insert(0, values[4])

root = tk.Tk()
root.title("SafeDrive – Smart Driving Assistant")
root.geometry("850x600")
root.configure(bg="#E3F2FD")
root.resizable(False, False)

title_label = tk.Label(root, text="🚘 SafeDrive – Smart Driving Assistant", font=("Arial", 18, "bold"), bg="#1565C0", fg="white", pady=10)
title_label.pack(fill="x")

frame_form = tk.Frame(root, padx=10, pady=10)
frame_form.pack(fill="x")

tk.Label(frame_form, text="Date (DD-MM-YYYY):").grid(row=0, column=0, sticky="w")
entry_date = tk.Entry(frame_form, width=20)
entry_date.grid(row=0, column=1, padx=5)

tk.Label(frame_form, text="Distance (km):").grid(row=0, column=2, sticky="w")
entry_distance = tk.Entry(frame_form, width=20)
entry_distance.grid(row=0, column=3, padx=5)

tk.Label(frame_form, text="Avg Speed (km/h):").grid(row=1, column=0, sticky="w")
entry_speed = tk.Entry(frame_form, width=20)
entry_speed.grid(row=1, column=1, padx=5)

tk.Label(frame_form, text="Safety Score (0-100):").grid(row=1, column=2, sticky="w")
entry_score = tk.Entry(frame_form, width=20)
entry_score.grid(row=1, column=3, padx=5)

frame_buttons = tk.Frame(root, pady=10)
frame_buttons.pack(fill="x")

tk.Button(frame_buttons, text="Add Trip", command=add_trip, width=12, bg="#4CAF50", fg="white").pack(side="left", padx=10)
tk.Button(frame_buttons, text="Update Trip", command=update_trip, width=12, bg="#2196F3", fg="white").pack(side="left", padx=10)
tk.Button(frame_buttons, text="Delete Trip", command=delete_trip, width=12, bg="#F44336", fg="white").pack(side="left", padx=10)
tk.Button(frame_buttons, text="Summary", command=show_summary, width=12, bg="#9C27B0", fg="white").pack(side="left", padx=10)
tk.Button(frame_buttons, text="Clear", command=clear_fields, width=12, bg="#607D8B", fg="white").pack(side="left", padx=10)

columns = ("#", "Date", "Distance", "Speed", "Safety Score")
tree = ttk.Treeview(root, columns=columns, show="headings", height=15)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=140, anchor="center")

tree.pack(fill="both", padx=10, pady=10)
tree.bind("<<TreeviewSelect>>", on_row_select)

refresh_table()
root.mainloop()