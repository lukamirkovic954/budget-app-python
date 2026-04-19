
import customtkinter as ctk
from tkinter import messagebox
import csv
import os

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("green")

CSV_FAJL = "troskovi.csv"
KOLONE = ["id", "datum", "opis", "kategorija", "iznos"]
odabrani_idx = -1


# ------------------ CSV ------------------

def ucitaj():
    if not os.path.exists(CSV_FAJL):
        return []
    with open(CSV_FAJL, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def sacuvaj():
    with open(CSV_FAJL, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=KOLONE)
        writer.writeheader()
        writer.writerows(podaci)

def sledeci_id():
    if not podaci:
        return 1
    return max(int(x["id"]) for x in podaci) + 1


# ------------------ GUI ------------------

root = ctk.CTk()
root.title("Budget App")
root.geometry("760x600")

header = ctk.CTkFrame(root, fg_color="#0D9488", height=60)
header.pack(fill="x")
header.pack_propagate(False)

ctk.CTkLabel(header, text="💰 Budget Tracker",
             font=("Georgia", 20, "bold"),
             text_color="white").pack(expand=True)

forma = ctk.CTkFrame(root)
forma.pack(fill="x", padx=16, pady=10)

ctk.CTkLabel(forma, text="Dodaj trosak",
             font=("Arial", 13, "bold")).grid(row=0, column=0, columnspan=8, sticky="w", padx=10)

polja = ["Datum", "Opis", "Kategorija", "Iznos"]
entries = []

for i, naziv in enumerate(polja):
    ctk.CTkLabel(forma, text=naziv).grid(row=1, column=i*2, padx=5, pady=8)
    e = ctk.CTkEntry(forma, width=120)
    e.grid(row=1, column=i*2+1, padx=5)
    entries.append(e)

entry_datum, entry_opis, entry_kategorija, entry_iznos = entries


# ------------------ FUNKCIJE ------------------

def odaberi(idx):
    global odabrani_idx
    odabrani_idx = idx
    prikazi()

def prikazi():
    for w in lista_frame.winfo_children():
        w.destroy()

    if not podaci:
        ctk.CTkLabel(lista_frame, text="Nema troskova").pack(pady=30)
        return

    for i, t in enumerate(podaci):
        boja = ("#a7f3d0", "#065f46") if i == odabrani_idx else ("gray90", "gray17")

        red = ctk.CTkFrame(lista_frame, fg_color=boja)
        red.pack(fill="x", pady=3, padx=5)
        red.bind("<Button-1>", lambda e, x=i: odaberi(x))

        ctk.CTkLabel(red, text=t["datum"], width=100).pack(side="left", padx=5)
        ctk.CTkLabel(red, text=t["opis"], width=150).pack(side="left")
        ctk.CTkLabel(red, text=t["kategorija"], width=120).pack(side="left")
        ctk.CTkLabel(red, text=t["iznos"] + " €", text_color="#F59E0B").pack(side="left")


def dodaj():
    datum = entry_datum.get()
    opis = entry_opis.get()
    kategorija = entry_kategorija.get()
    iznos = entry_iznos.get()

    if opis == "" or iznos == "":
        messagebox.showwarning("Greska", "Unesi opis i iznos!")
        return

    novi = {
        "id": sledeci_id(),
        "datum": datum,
        "opis": opis,
        "kategorija": kategorija,
        "iznos": iznos
    }

    podaci.append(novi)
    sacuvaj()
    prikazi()

    for e in entries:
        e.delete(0, "end")


def obrisi():
    global odabrani_idx

    if odabrani_idx == -1:
        messagebox.showwarning("Greska", "Odaberi trosak!")
        return

    podaci.pop(odabrani_idx)
    odabrani_idx = -1
    sacuvaj()
    prikazi()


def ukupno():
    suma = 0
    for t in podaci:
        try:
            suma += float(t["iznos"])
        except:
            pass
    messagebox.showinfo("Ukupno", f"Ukupni troskovi: {suma:.2f} €")


# ------------------ LISTA ------------------

lista_frame = ctk.CTkScrollableFrame(root)
lista_frame.pack(fill="both", expand=True, padx=16, pady=10)

dugmad = ctk.CTkFrame(root, fg_color="transparent")
dugmad.pack(pady=10)

ctk.CTkButton(dugmad, text="Dodaj", command=dodaj).pack(side="left", padx=10)
ctk.CTkButton(dugmad, text="Obrisi", command=obrisi).pack(side="left", padx=10)
ctk.CTkButton(dugmad, text="Ukupno", command=ukupno).pack(side="left", padx=10)


# ------------------ START ------------------

podaci = ucitaj()
prikazi()

root.mainloop()