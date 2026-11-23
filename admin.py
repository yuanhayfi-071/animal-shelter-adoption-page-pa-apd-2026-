from utils import show_table, userdata_row, DATAUSER_HEADER, detail_user_row, DETAILUSER_HEADER, show_table, adoptionRequest_row, ADOPTREQ_HEADER, input_validation, daftar_username_row, DAFTAR_USERNAME_HEADER
from data import users, adoption_req, animal_data
from utils import show_table, userdata_row, DATAUSER_HEADER, clear_terminal, show_table, adoptionRequest_row, ADOPTREQ_HEADER, input_validation
from data import users, adopsi_req, animal_data
import inquirer

def data_user():
    show_table(userdata_row(), DATAUSER_HEADER)

def detail_user():
    show_table(daftar_username_row(), DAFTAR_USERNAME_HEADER)
    username = input("input username to see the detail user.\n> ").lower()
    if username in users:
        show_table(detail_user_row(username), DETAILUSER_HEADER)
    else:
        print(f'user {username} tidak ditemukan')
    
def delete_user():
    username_list = list(set([user for user in users]))
    question = [
        inquirer.List(
            name="choosen user",
            message="pilih user yang ingin dihapus atau kembali",
            choices=username_list + ['kembali'],
            default=username_list[0]
    )
    ]
    answer = inquirer.prompt(question)
    choosen_user = answer['choosen user'].lower()
    if choosen_user in users:
        del users[choosen_user]
        print(f"user {choosen_user} berhasil dihapus")

def tambah_hewan():
    idbaru = input_validation(req_type="str", msg = "Tolong masukkan id hewan yang baru. \n> ")
    namahewanbaru = input_validation(req_type="str", msg = "Tolong masukkan nama hewan yang baru.\n> ")
    namaspeciesbaru = input_validation(req_type="str", msg = "Tolong masukkan nama species yang baru.\n> ") 
    namavarietasbaru = input_validation(req_type="str", msg = "Tolong masukkan nama varietas yang baru.\n> ")
    umurbaru = input_validation(req_type="str", msg = "Tolong masukkan umur baru yang baru(3 tahun, 10 bulan, dll).\n> ") 
    namajeniskelaminbaru = input_validation(req_type="str", msg = "Tolong masukkan nama jenis kelamin hewan baru.\n> ")
    catatanbaru = input_validation(req_type="str", msg = "Tolong masukkan catatan baru. \n> ")

    umurbaru = umurbaru.split()
    if umurbaru[0].isdigit:
        umurbaru[0] = int(umurbaru[0])
    else: 
        print("kata pertama harus berupa angka!")
        return
     
    animal_data[idbaru] = {
        'nama': namahewanbaru,
        "species": namaspeciesbaru,
        "variety": namavarietasbaru,
        "age": umurbaru,
        "sex": namajeniskelaminbaru,
        "avail_adopt": True,
        "notes": catatanbaru,
    }

def hapus_hewan():
    hewanyangmaudihapus = input_validation(req_type="str", msg = "Masukkan id hewan yang ingin dihapus. \n> ")
    if hewanyangmaudihapus in animal_data:
        del animal_data[hewanyangmaudihapus]
        print(f"{hewanyangmaudihapus} berhasil dihapus!")
    else: 
        print("id tersebut tidak ditemukan!")

def edit_hewan():
    hewanyangingindiedit = input_validation(req_type="str", msg = "Masukkan id hewan yang ingin diedit")
    if hewanyangingindiedit not in animal_data:
        print("id tersebut tidak ditemukan!")
        return
        
    daftaratribut = ['nama', "species", "variety", "age", "sex", "avail_adopt", "notes"]
    questions = [
        inquirer.List(
            name = 'pilih atribut',
            message = 'pilih atribut yang ingin diedit',
            choices = daftaratribut,
            default = daftaratribut[0]
        )
    ]

    jawaban = inquirer.prompt(questions)
    atributyangterpilih = jawaban['pilih atribut']
    if hewanyangingindiedit in animal_data:
        animal_data[hewanyangingindiedit][atributyangterpilih] = input_validation(req_type="str", msg = "Masukkan nilai atribut baru")
        print(f"atribut {atributyangterpilih} berhasil diedit!")  

def kelola_user():
    while True:
        clear_terminal()
        print(f"\nMENU KELOLA USER")
        show_table(userdata_row(), DATAUSER_HEADER)
        print("")
        pertanyaan = [
            inquirer.List(
                name="pilihan",
                message="Pilih pengguna untuk dihapus",
                choices=[user for user in users.keys() if user !=  "tiki"] + ["Kembali"],
            )
        ]
        jawaban = inquirer.prompt(pertanyaan)
        user_terpilih = jawaban["pilihan"]
        if jawaban is None or jawaban["pilihan"] == "Kembali":
            return
        
        pertanyaan = [
            inquirer.List(
                name ="konfirmasi",
                message = "Hapus pengguna?",
                choices= ["Ya", "Tidak"]
            )
        ]
        jawaban = inquirer.prompt(pertanyaan)
        if jawaban["konfirmasi"] == "Ya":
            del users[user_terpilih]
            print(f"Pengguna {user_terpilih} telah dihapus!")
        continue

def kelola_hewan():
    while True:
        clear_terminal()
        print(f"\nMENU KELOLA HEWAN")
        submenu = {
            "Tambah hewan": tambah_hewan,
            "Edit hewan": edit_hewan,
            "Hapus hewan": hapus_hewan,
        }
        pertanyaan = [
            inquirer.List(
                name="pilihan",
                message="Pilih menu",
                choices=list(submenu.keys()) + ["Kembali"],
            )
        ]
        jawaban = inquirer.prompt(pertanyaan)
        if jawaban is None or jawaban["pilihan"] == "Kembali":
            return

        submenu[jawaban["pilihan"]]() #panggil submenu yg dipilih

def kelola_adopsi():
    while True:
        clear_terminal()
        adaRequest = show_table(adoptionRequest_row(), ADOPTREQ_HEADER)
        if not adaRequest:
            return
        
        print(f"\nMENU KELOLA ADOPSI")
        if adopsi_req:
            adoptRequest_list = list(set([animal for animal in adopsi_req]))
            questions = [
                inquirer.List(
                    name = 'choose_request',
                    message = 'Pilih pengajuan atau kembali',
                    choices = adoptRequest_list + ['Kembali'],
                    default = adoptRequest_list[0]
                )
            ]
            answers = inquirer.prompt(questions)
            chosen_request = answers['choose_request']
            if not answers or chosen_request == 'Kembali':
                return

            pertanyaan = [
                inquirer.List(
                    name = 'setujui?',
                    message  ='Setujui pengajuan?',
                    choices = ['Ya', 'Tidak'],
                    default = 'Ya'
                )
            ]
            jawaban = inquirer.prompt(pertanyaan)
            if not jawaban:
                return
            
            disetujui = jawaban['setujui?']
            if disetujui == "Ya":
                teradopsi = animal_data.pop(chosen_request)
                print(f"Pengajuan adopsi {teradopsi['nama']} disetujui!")
            else:
                print(f"Pengajuan adopsi {animal_data[chosen_request]['nama']} ditolak!")
                animal_data[chosen_request]['avail_adopt'] = True
            del(adopsi_req[chosen_request])

def navigasi_admin():
    menu = {
        "Kelola User": kelola_user,
        "Kelola Hewan": kelola_hewan,
        "Pengajuan Adopsi": kelola_adopsi,
    }
    while True:
        print("\nMENU NAVIGASI ADMIN")
        pertanyaan = [
            inquirer.List(
                name="pilihan",
                message="Pilih menu",
                choices=list(menu.keys()) + ["Kembali"],
            )
        ]
        jawaban = inquirer.prompt(pertanyaan)
        if not jawaban or jawaban["pilihan"] == "Kembali":
            return

        menu[jawaban["pilihan"]]()

        menu[jawaban["pilihan"]]() #panggil menu yg dipilih
        clear_terminal(1.5, "Mengembalikan ke navigasi...")