import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from tkcalendar import DateEntry # instalacija: pip install tkcalendar
from datetime import datetime
import xml.etree.ElementTree as ET
import csv
import os


# -------------------- MODEL -------------------- #
class Task:
    def __init__(self, opis, rok, prioritet="Normalan", status="Nedovršen"):
        if isinstance(rok, str):
            rok = datetime.strptime(rok, "%Y-%m-%d")
        elif hasattr(rok, "year"):
            rok = datetime(rok.year, rok.month, rok.day)

        self.opis = opis
        self.rok = rok
        self.prioritet = prioritet
        self.status = status

    def to_xml(self, parent):
        t = ET.SubElement(parent, "task")
        ET.SubElement(t, "opis").text = self.opis
        ET.SubElement(t, "rok").text = self.rok.strftime("%Y-%m-%d")
        ET.SubElement(t, "prioritet").text = self.prioritet
        ET.SubElement(t, "status").text = self.status

    @staticmethod
    def from_xml(elem):
        return Task(
            elem.find("opis").text,
            elem.find("rok").text,
            elem.find("prioritet").text,
            elem.find("status").text,
        )


class PriorityTask(Task):
    def __init__(self, opis, rok, prioritet="Visok", status="Nedovršen"):
        super().__init__(opis, rok, prioritet, status)


# -------------------- DATA MANAGER -------------------- #
class TaskStorage:
    def __init__(self, filename="tasks.xml"):
        self.filename = filename
        self.tasks = []
        self.ucitaj_xml()

    def spremi_xml(self):
        root = ET.Element("tasks")
        for task in self.tasks:
            task.to_xml(root)
        tree = ET.ElementTree(root)
        tree.write(self.filename, encoding="utf-8", xml_declaration=True)

    def ucitaj_xml(self):
        if not os.path.exists(self.filename):
            return
        tree = ET.parse(self.filename)
        root = tree.getroot()
        self.tasks = [Task.from_xml(t) for t in root.findall("task")]

    def dodaj_task(self, task):
        self.tasks.append(task)
        self.spremi_xml()

    def obrisi_task(self, index):
        if 0 <= index < len(self.tasks):
            del self.tasks[index]
            self.spremi_xml()

    def ocisti_dovrsene(self):
        self.tasks = [t for t in self.tasks if t.status != "Dovršen"]
        self.spremi_xml()


# -------------------- GUI -------------------- #
class TaskApp:
    def __init__(self, root):
        self.root = root
        self.root.title("TaskMaster Pro – Professional Upgrade")
        self.storage = TaskStorage()

        self.filter_var = tk.StringVar(value="Svi")

        self.kreiraj_sucelje()
        self.popuni_treeview()

    def kreiraj_sucelje(self):

        # FILTER
        ttk.Label(self.root, text="Filter:").grid(row=0, column=0, padx=5, pady=5)
        filter_box = ttk.Combobox(
            self.root,
            textvariable=self.filter_var,
            values=["Svi", "Nedovršeni", "Dovršeni", "Visoki prioritet", "Ističe uskoro"],
            state="readonly",
            width=20
        )
        filter_box.grid(row=0, column=1, padx=5, pady=5)
        filter_box.bind("<<ComboboxSelected>>", lambda e: self.popuni_treeview())

        # TREEVIEW
        columns = ("Opis", "Rok", "Prioritet", "Status")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings", height=15)

        for col in columns:
            self.tree.heading(col, text=col, command=lambda c=col: self.sort_treeview(c, False))
            self.tree.column(col, width=150)

        self.tree.grid(row=1, column=0, columnspan=4, padx=5, pady=5)
        self.tree.bind("<Double-1>", self.uredi_zadatak)

        # UNOS ZADATAKA
        ttk.Label(self.root, text="Opis:").grid(row=2, column=0, padx=5)
        self.opis_entry = ttk.Entry(self.root, width=30)
        self.opis_entry.grid(row=2, column=1, padx=5)

        ttk.Label(self.root, text="Rok:").grid(row=2, column=2, padx=5)
        self.rok_entry = DateEntry(self.root, date_pattern="yyyy-mm-dd")
        self.rok_entry.grid(row=2, column=3, padx=5)

        ttk.Label(self.root, text="Prioritet:").grid(row=3, column=0, padx=5)
        self.prioritet_combo = ttk.Combobox(
            self.root, values=["Nizak", "Normalan", "Visok"], state="readonly", width=15
        )
        self.prioritet_combo.set("Normalan")
        self.prioritet_combo.grid(row=3, column=1, padx=5)

        ttk.Button(self.root, text="Dodaj zadatak", command=self.dodaj_zadatak).grid(row=3, column=3, padx=5, pady=10)

        # DONJI GUMBI
        ttk.Button(self.root, text="Obriši dovršene", command=self.ocisti_dovrsene).grid(row=4, column=0, pady=5)
        ttk.Button(self.root, text="Export to CSV", command=self.export_csv).grid(row=4, column=1, pady=5)
        ttk.Button(self.root, text="O aplikaciji", command=self.show_about).grid(row=4, column=2, pady=5)

        # FOOTER
        footer = ttk.Label(self.root, text="TaskMaster Pro v1.0 – Autor: Borna  |  2025.",
                           anchor="center")
        footer.grid(row=5, column=0, columnspan=4, pady=10)

    def popuni_treeview(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        filter_type = self.filter_var.get()
        now = datetime.now()

        for index, task in enumerate(self.storage.tasks):

            if filter_type == "Nedovršeni" and task.status == "Dovršen":
                continue
            if filter_type == "Dovršeni" and task.status != "Dovršen":
                continue
            if filter_type == "Visoki prioritet" and task.prioritet != "Visok":
                continue
            if filter_type == "Ističe uskoro" and (task.rok - now).days > 7:
                continue

            self.tree.insert("", "end", iid=f"{index}",
                             values=(task.opis, task.rok.strftime("%Y-%m-%d"),
                                     task.prioritet, task.status))

    def dodaj_zadatak(self):
        opis = self.opis_entry.get().strip()
        rok = self.rok_entry.get_date()
        prioritet = self.prioritet_combo.get()

        if not opis:
            messagebox.showwarning("Upozorenje", "Unesite opis zadatka.")
            return

        new_task = Task(opis, rok, prioritet)
        self.storage.dodaj_task(new_task)
        self.popuni_treeview()

    def uredi_zadatak(self, event):
        item_id = self.tree.focus()
        if not item_id:
            return

        task = self.storage.tasks[int(item_id)]

        edit_window = tk.Toplevel(self.root)
        edit_window.title("Uredi zadatak")

        ttk.Label(edit_window, text="Opis:").grid(row=0, column=0, padx=5, pady=5)
        opis_entry = ttk.Entry(edit_window, width=30)
        opis_entry.insert(0, task.opis)
        opis_entry.grid(row=0, column=1)

        ttk.Label(edit_window, text="Rok:").grid(row=1, column=0, padx=5, pady=5)
        rok_entry = DateEntry(edit_window, date_pattern="yyyy-mm-dd")
        rok_entry.set_date(task.rok)
        rok_entry.grid(row=1, column=1)

        ttk.Label(edit_window, text="Prioritet:").grid(row=2, column=0, padx=5, pady=5)
        prioritet_combo = ttk.Combobox(edit_window, values=["Nizak", "Normalan", "Visok"], state="readonly")
        prioritet_combo.set(task.prioritet)
        prioritet_combo.grid(row=2, column=1)

        ttk.Label(edit_window, text="Status:").grid(row=3, column=0, padx=5, pady=5)
        status_combo = ttk.Combobox(edit_window, values=["Nedovršen", "Dovršen"], state="readonly")
        status_combo.set(task.status)
        status_combo.grid(row=3, column=1)

        def spremi_promjene():
            task.opis = opis_entry.get()
            task.rok = rok_entry.get_date()
            task.prioritet = prioritet_combo.get()
            task.status = status_combo.get()
            self.storage.spremi_xml()
            self.popuni_treeview()
            edit_window.destroy()

        ttk.Button(edit_window, text="Spremi", command=spremi_promjene).grid(row=4, column=0, columnspan=2, pady=10)

    def sort_treeview(self, col, reverse):
        data = [(self.tree.set(k, col), k) for k in self.tree.get_children("")]

        if col == "Rok":
            data.sort(key=lambda t: datetime.strptime(t[0], "%Y-%m-%d"), reverse=reverse)
        else:
            data.sort(reverse=reverse)

        for index, (val, k) in enumerate(data):
            self.tree.move(k, "", index)

        self.tree.heading(col, command=lambda: self.sort_treeview(col, not reverse))

    def ocisti_dovrsene(self):
        if messagebox.askyesno("Potvrda", "Želite li trajno obrisati sve dovršene zadatke?"):
            self.storage.ocisti_dovrsene()
            self.popuni_treeview()

    def export_csv(self):
        filename = filedialog.asksaveasfilename(defaultextension=".csv",
                                                filetypes=[("CSV Files", "*.csv")])
        if not filename:
            return

        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Opis", "Rok", "Prioritet", "Status"])
            for task in self.storage.tasks:
                writer.writerow([task.opis, task.rok.strftime("%Y-%m-%d"),
                                 task.prioritet, task.status])

        messagebox.showinfo("Uspjeh", f"Podaci su uspješno izvezeni u {filename}")

    def show_about(self):
        about = tk.Toplevel(self.root)
        about.title("O aplikaciji – TaskMaster Pro")
        about.geometry("500x400")
        about.resizable(False, False)

        text = """
TaskMaster Pro – Professional Upgrade Edition
----------------------------------------------
Autor: Borna
Godina: 2025.

TaskMaster Pro je napredna aplikacija za upravljanje zadacima 
dizajnirana prema profesionalnim softverskim standardima.

Glavne značajke:
• Unos, uređivanje i brisanje zadataka
• Razlikovanje običnih i prioritetnih zadataka
• Filtriranje po statusu i prioritetu
• Sortiranje klikom na zaglavlje stupca
• Datum preko DateEntry widgeta
• Uređivanje zadataka dvostrukim klikom
• Export u CSV i automatsko spremanje u XML
• Vizualno organiziran prikaz pomoću Treeview tablice

Aplikaciju je izrađena u sklopu završnog projekta.
        """

        label = tk.Label(about, text=text, justify="left", font=("Arial", 11))
        label.pack(padx=10, pady=10)


if __name__ == "__main__":
    root = tk.Tk()
    app = TaskApp(root)
    root.mainloop()