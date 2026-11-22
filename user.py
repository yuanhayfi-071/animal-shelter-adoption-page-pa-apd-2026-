from data import animal_data, adoption_req
from utils import clear_terminal, allAnimal_row, show_table, ANI_HEADER, profile, show_aniDetail
import inquirer
import sys

def user_menu(session):
    clear_terminal(1.5, "Membersihkan terminal...")
    while True:
        print("""
MENU NAVIGASI PENGGUNA
1. Profil Saya
2. Telusur, Cari, & Saring
3. Ajukan Adopsi
4. Kembali
""")
        question = [
            inquirer.List(
                name = 'navigate_to',
                message = 'Apa yang ingin anda lakukan?',
                choices = ['Profil Saya','Telusur, Cari, & Saring','Ajukan Adopsi', 'Kembali'],
                default = 'My Profile'
            )
        ]
        try:
            answer = inquirer.prompt(question)
            action = answer['navigate_to']
            if answer is None:
                print("\nDibatalkan oleh pengguna.")
                sys.exit(0)
            elif action == 'Profil Saya':
                clear_terminal(0, None)
                profile(session)
            elif action == 'Telusur, Cari, & Saring':
                clear_terminal(0, None)
                search_filter()
            elif action == 'Ajukan Adopsi':
                clear_terminal(0, None)
                adoption(session)
            elif action == 'Kembali':
                clear_terminal(1.5, "Mengembalikan ke halaman login...")
                return
        except KeyboardInterrupt:
            print("\nProgram dihentikan. Sampai jumpa!")
            sys.exit(0)

def search_filter():
    while True:
        print("""
HALAMAN TELUSUR, CARI, & SARING
1. Tampilkan semua hewan -> <kosong>,
2. Cari hewan berdasarkan nama -> <nama>,
3. Saring hewan berdasarkan spesies -> /f,
4. Kembali ke menu -> /r.
""")
        action = input(f"\n> ").lower()
        clear_terminal(0, None)
        if not action:
            show_table(allAnimal_row(animal_data), ANI_HEADER, showDetail=True)
            continue

        if action == "/r":
            break

        filtered_list = {}
        if action == "/f":
            speciesList = list(set([animal['species'] for animal in animal_data.values()]))
            question = [
                inquirer.List(
                    name="filterBy",
                    message="Pilih spesies untuk disaring",
                    choices=speciesList,
                    default=speciesList[0]
                )
            ]
            answer = inquirer.prompt(question)
            chosenSpecies = answer['filterBy'].lower()
            for aniID, detail in animal_data.items():
                if chosenSpecies in detail['species'].lower():
                    filtered_list[aniID] = detail
       
        else:
            for aniID, detail in animal_data.items():
                if action in detail['name'].lower():
                    filtered_list[aniID] = detail
        
        if not filtered_list:
            print("Hewan tidak ditemukan!")
            input("Masukkan apa saja untuk kembali.\n> ")
            clear_terminal(0, None)
            continue
        else:
            show_table(allAnimal_row(filtered_list), ANI_HEADER, showDetail=True)   

def adoption(session):
    while True:
        option = input("""
HALAMAN ADOPSI
1. Ajukan adopsi -> <ID hewan>,
2. Kembali ke menu -> /r
""").lower()
    
        if option == "/r":
            return
        else:
            if option in animal_data:
                adoption_req[option] = {'requester': session, 'status': 'Pending'}
                animal_data[option]['avail_adopt'] = False
                print(f"Permintaan adopsi {animal_data[option]['name']} diajukan!")
                input("Masukkan apa saja untuk kembali.\n> ")
                return
        print("Perintah tidak ditemukan.")
        clear_terminal(1, None)