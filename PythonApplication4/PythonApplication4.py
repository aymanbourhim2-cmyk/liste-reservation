import tkinter as tk
from tkinter import Variable, messagebox
from tkcalendar import Calendar
from datetime import datetime, timedelta

reservations = {}
MAX = 20

def afficher(event=None):
    date = cal.get_date()
    liste.delete(0, tk.END)
    for i, n in enumerate(reservations.get(date, []), 1):
        liste.insert(tk.END, f"{i}. {n}")
    p = MAX - len(reservations.get(date, []))
    if p > 0:
        info.config(text=f"{p}/{MAX} places libres", fg="green")
    else:
        info.config(text="Complet!", fg="red")

def reserver():
    date = cal.get_date()
    nom = nom_entry.get().strip()
    if not nom:
        messagebox.showwarning("Erreur", "Entrez un nom")
        return
    if date not in reservations:
        reservations[date] = []
    if nom in reservations[date]:
        messagebox.showwarning("Erreur", "Client deja existe!")
        return
    if len(reservations[date]) >= MAX:
        d = datetime.strptime(date, "%Y-%m-%d")
        for i in range(1, 365):
            j = (d + timedelta(days=i)).strftime("%Y-%m-%d")
            if len(reservations.get(j, [])) < MAX:
                messagebox.showinfo("Complet", f"Prochain jour libre: {j}")
                return
        return
    reservations[date].append(nom)
    nom_entry.delete(0, tk.END)
    messagebox.showinfo("OK", f"{nom} reserve le {date}")
    afficher()

def annuler():
    s = liste.curselection()
    if not s:
        return
    date = cal.get_date()
    reservations[date].pop(s[0])
    afficher()

root = tk.Tk()
root.title("Reservation")

cal = Calendar(root, date_pattern="yyyy-mm-dd")
cal.pack(pady=10)
cal.bind("<<CalendarSelected>>", afficher)

info = tk.Label(root, font=("Arial", 12, "bold"))
info.pack()

tk.Label(root, text="Nom:").pack()
nom_entry = tk.Entry(root)
nom_entry.pack()

tk.Button(root, text="Reserver", command=reserver).pack(pady=5)
tk.Button(root, text="Annuler", command=annuler).pack()

liste = tk.Listbox(root, width=30, height=8)
liste.pack(pady=10)

afficher()
root.mainloop()



