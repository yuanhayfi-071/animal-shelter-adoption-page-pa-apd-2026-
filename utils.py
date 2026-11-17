from tabulate import tabulate
import os
import time
from data import animal_data, users

ANI_HEADER = ("Animal ID", "Name", "Species", "Sex")
ANIDETAIL_HEADER = ("Animal ID", "Name", "Species", "Variety", "Age", "Sex", "Notes")
DASHBOARD_HEADER = ("Nama", "Email", "Jumlah diadopsi")
DATAUSER_HEADER = ("Username", "ID", "Role")
DETAILUSER_HEADER = ("Username", "Nama", "Email", "Jumlah diadopsi")

def clear_terminal(count=1, msg="Clearing terminal..."):
    if msg != None:
        print(f"\n{msg}")
    time.sleep(count)
    os.system('cls' if os.name == 'nt' else 'clear')

def input_validation(req_type="str", msg="Input a value.\n> "):
    while True:
        value = input(msg).strip()
        try:
            if not value:
                raise ValueError("Value cannot be empty!")
            elif req_type == "int":
                if not value.isdigit():
                    raise ValueError("Value has to be a number!")
                return int(value)
            return value
        except ValueError as e:
            print(e)

def show_dashboard(row, header):
    print(tabulate(row, header, tablefmt="grid"))

def show_table(rows, headers, slots=10):
    print("")
    if not rows:
        print("Currently empty!")
        return

    total_pages = (len(rows) + slots - 1) // slots #hitung pages dg. pembulatan ke atas
    page_num = 0

    while True:
        start = page_num * slots #penomoran item per-halaman
        end = start + slots
        rows_inPage = rows[start:end]

        print("")
        print(f"Page {page_num + 1}/{total_pages}")
        print(tabulate(rows_inPage, headers, tablefmt="grid"))

        action = input("Type 'n' to next, 'p' previous, or 'c' close.\n> ").strip().lower()
        if action == 'n' and page_num < total_pages - 1:
            page_num += 1
        elif action == 'p' and page_num > 0:
            page_num -= 1
        elif action == 'c':
            clear_terminal()
            return
        else:
            print("Invalid input!")       

def dashboard_row(session):
    item = users[session]['dashboard']
    return [
    [item['nama'], item['email'], item['jumlah_diadopsi']]
    ]

def profile(session):
    show_dashboard(dashboard_row(session), DASHBOARD_HEADER)
    input("Enter anything to close.\n> ")

def allAnimal_row(collection=animal_data):
    return [
        [key, item['name'], item['species'], item['sex']]
        for key, item in collection.items()
    ]

def aniDetail_row(aniID):
    item = animal_data[aniID]
    return [
        [aniID, item['name'], item['species'], item['variety'], f"{item['age'][0]} {item['age'][1]}", item['sex'], item['notes']]
    ]

def userdata_row():
    return [
        [key, item['id'], item['role']]
        for key, item in users.items()
    ]

def detail_user_row(username):
    item = users[username]
    return [
        [username, item['dashboard']['nama'], item['dashboard']['email'], item['dashboard']['jumlah_diadopsi']]
    ]