TaskMaster Pro – Advanced To-Do Manager

Unaprijeđeni projekt učenika u sklopu nastave programiranja

📌 O projektu

TaskMaster Pro je napredna aplikacija za upravljanje zadacima, razvijena kao učenički projekt i naknadno unaprijeđena prema profesionalnim standardima.
Projekt demonstrira rad s grafičkim sučeljem (Tkinter), objektno orijentiranim programiranjem, radom s datumima, spremanjem podataka u XML te modernim prikazom putem Treeview tablice.

Cilj projekta bio je učeniku omogućiti razumijevanje:

OOP (nasljeđivanje, modeli podataka)

GUI aplikacija u Pythonu

rada s vanjskim datotekama (XML, CSV)

praktične upotrebe datetime objekata

profesionalne organizacije koda (Model–View–Controller princip)

⭐ Ključne funkcionalnosti
✔ Dodavanje zadataka

opis

rok (DateEntry kalendarski widget)

razina prioriteta (Nizak / Normalan / Visok)

✔ Prošireni prikaz zadataka (Treeview)

sortiranje po svim stupcima (klik zaglavlja)

dvostruki klik otvara prozor za uređivanje

status dovršenosti (Nedovršen / Dovršen)

✔ Filtriranje

Svi

Nedovršeni

Dovršeni

Visoki prioritet

Ističe uskoro (u sljedećih 7 dana)

✔ Upravljanje podacima

automatsko spremanje u XML

čitanje zadataka pri pokretanju aplikacije

export u CSV

✔ Uređivanje i brisanje

uređivanje svih polja zadatka u posebnom prozoru

brisanje svih dovršenih zadataka jednim klikom

🏗 Struktura projekta (MVC pristup)
Task (model)
PriorityTask (model)
TaskStorage (data manager)
TaskApp (GUI – View + Controller)


✔ Model i logika podataka su odvojeni od GUI-a, što je profesionalna praksa u razvoju softvera.

📂 Korištene tehnologije

Python 3.x

Tkinter (ttk)

tkcalendar

xml.etree.ElementTree

datetime

CSV modul

▶ Pokretanje projekta

1️⃣ Instalirati potrebne pakete

pip install tkcalendar


2️⃣ Pokrenuti aplikaciju

python taskmaster_pro.py

🎓 Edukativna vrijednost

Ovaj projekt predstavlja izuzetno kvalitetnu vježbu za učenje:

objektno orijentiranog programiranja

dizajna korisničkog sučelja

rada s formatima datoteka (XML, CSV)

stvaranja praktične aplikacije iz stvarnog života

Projekt je izvorno napravio učenik, a zatim unaprijeđen za potrebe demonstracije najboljih metoda pisanja koda i izrade GUI aplikacija.

📘 Licenca

Projekt je namijenjen za obrazovne svrhe i slobodan je za korištenje u nastavi i samostalnom učenju.
