from tabulate import tabulate
import os
import time
from data import animal_data, users, adoption_req
import inquirer

ANI_HEADER = ("Animal ID", "Name", "Species", "Available?")
ANIDETAIL_HEADER = ("Animal ID", "Name", "Species", "Variety", "Age", "Sex", "Available?", "Notes")
DASHBOARD_HEADER = ("Nama", "Email", "Jumlah diadopsi")
ADOPTREQ_HEADER = ("ID Hewan", "Pengaju", "Status")
DATAUSER_HEADER = ("Username", "ID", "Role")
DETAILUSER_HEADER = ("Username", "Nama", "Email", "Jumlah diadopsi")
DAFTAR_USERNAME_HEADER = (["Daftar Username"])

def clear_terminal(count=1, msg="Clearing terminal..."):
    if msg != None:
        print(f"\n{msg}")
    time.sleep(count)
    os.system("cls || clear")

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

def show_aniDetail(shownList):
    questions = [
        inquirer.List(
            name = 'pilih_hewan',
            message = "Pilih hewan untuk dicek detailnya!",
            choices = shownList + ["Kembali"],
            default = shownList[0]
        )
    ]
    answers = inquirer.prompt(questions)
    aniID = answers['pilih_hewan']
    if aniID == "Kembali":
        return
    show_table(aniDetail_row(aniID), ANIDETAIL_HEADER)

def show_dashboard(row, header):
    print(tabulate(row, header, tablefmt="grid"))

def show_table(rows, headers, slots=10, showDetail=False):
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

        if showDetail == True:
            shownList = []
            for row in rows:
                shownList.append(row[0])
            show_aniDetail(shownList)

        action = input("Type 'n' to next, 'p' previous, or 'c' close.\n> ").strip().lower()
        if action == 'n' and page_num < total_pages - 1:
            page_num += 1
        elif action == 'p' and page_num > 0:
            page_num -= 1
        elif action == 'c':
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
    input("Masukkan apa saja untuk kembali.\n> ")
    clear_terminal(0, None)

def allAnimal_row(collection=animal_data):
    return [
        [key, item['name'], item['species'], ('✅' if item['avail_adopt'] == True else '❌')]
        for key, item in collection.items()
    ]

def aniDetail_row(aniID):
    item = animal_data[aniID]
    return [
        [aniID, item['name'], item['species'], item['variety'], f"{item['age'][0]} {item['age'][1]}", item['sex'], ('✅' if item['avail_adopt'] == True else '❌'), item['notes']]
    ]

def adoptionRequest_row():
    return [
        [key, item['requester'], item['status']]
        for key, item in adoption_req.items()
    ]

def userdata_row():
    return [
        [key, item['id'], item['role']]
        for key, item in users.items()
    ]

def detail_user_row(username):
    if username not in users:
        return None
    item = users[username]
    return [
        [username, item['dashboard']['nama'], item['dashboard']['email'], item['dashboard']['jumlah_diadopsi']]
        ]

def daftar_username_row():
    return [[key] for key in users]