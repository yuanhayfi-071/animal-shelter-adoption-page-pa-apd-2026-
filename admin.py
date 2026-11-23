from utils import show_table, userdata_row, DATAUSER_HEADER, detail_user_row, DETAILUSER_HEADER, show_table, adoptionRequest_row, ADOPTREQ_HEADER, input_validation, daftar_username_row, DAFTAR_USERNAME_HEADER
from data import users, adoption_req, animal_data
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
        "name": namahewanbaru,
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
        
    daftaratribut = ["name", "species", "variety", "age", "sex", "avail_adopt", "notes"]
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

def check_adoptRequest():
    show_table(adoptionRequest_row(), ADOPTREQ_HEADER)

def manage_adoptRequest():
    if adoption_req:
        adoptRequest_list = list(set([animal for animal in adoption_req]))
        questions = [
            inquirer.List(
                name = 'choose_request',
                message = 'Pilih pengajuan atau kembali',
                choices = adoptRequest_list + ['Kembali'],
                default = adoptRequest_list[0]
            ),
            inquirer.List(
                name = 'accept?',
                message  ='Setujui pengajuan?',
                choices = ['Ya', 'Tidak'],
                default = 'Ya'
            )
        ]
        answers = inquirer.prompt(questions)
        chosen_request = answers['choose_request']
        accepted = answers['accept?']
        if chosen_request == 'Kembali':
            return
        if accepted == "Ya":
            teradopsi = animal_data.pop(chosen_request)
            print(f"Pengajuan adopsi {teradopsi['name']} disetujui!")
        else:
            print(f"Pengajuan adopsi {animal_data[chosen_request]['name']} ditolak!")
            animal_data[chosen_request]['avail_adopt'] = True
        del(adoption_req[chosen_request])
        
def menu_user():
    aksi = {
        "Lihat data user": data_user,
        "Lihat detail user": detail_user,
        "Hapus user": delete_user,
    }
    jalankan_submenu("MENU KELOLA USER", aksi)

def menu_hewan():
    aksi = {
        "Tambah hewan": tambah_hewan,
        "Edit hewan": edit_hewan,
        "Hapus hewan": hapus_hewan,
    }
    jalankan_submenu("MENU KELOLA HEWAN", aksi)

def menu_adopsi():
    aksi = {
        "Lihat pengajuan adopsi": check_adoptRequest,
        "Kelola pengajuan adopsi": manage_adoptRequest,
    }
    jalankan_submenu("MENU PENGAJUAN ADOPSI", aksi)

def jalankan_submenu(judul, aksi):
    while True:
        print(f"\n=== {judul} ===")
        pertanyaan = [
            inquirer.List(
                name="pilihan",
                message="Pilih menu",
                choices=list(aksi.keys()) + ["Kembali"],
            )
        ]
        jawaban = inquirer.prompt(pertanyaan)

        if jawaban is None or jawaban["pilihan"] == "Kembali":
            return

        aksi[jawaban["pilihan"]]()

def menu_admin():
    menu = {
        "Kelola User": menu_user,
        "Kelola Hewan": menu_hewan,
        "Pengajuan Adopsi": menu_adopsi,
    }

    while True:
        print("\n=== MENU UTAMA ADMIN ===")
        pertanyaan = [
            inquirer.List(
                name="pilihan",
                message="Pilih menu",
                choices=list(menu.keys()) + ["Keluar"],
            )
        ]
        jawaban = inquirer.prompt(pertanyaan)

        if jawaban is None or jawaban["pilihan"] == "Keluar":
            print("Terima kasih, sampai jumpa!")
            break

        menu[jawaban["pilihan"]]()
