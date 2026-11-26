from data import animal_data, adopsi_req
from utils import saring_hewan, clear_terminal, show_table, tampilkan_detail_hewan
from table_templates import ANIMAL_BARIS, ANIMAL_DETAIL_BARIS
import inquirer

def navigasi_user(session):
    while True:
        clear_terminal(1.5, "Membersihkan terminal...")
        print("""
MENU NAVIGASI PENGGUNA
""")
        question = [
            inquirer.List(
                name = 'navigate_to',
                message = 'Apa yang ingin anda lakukan?',
                choices = ['Telusur, Cari, & Saring','Ajukan Adopsi', 'Kembali']
            )
        ]
        answer = inquirer.prompt(question)
        action = answer['navigate_to']
        if not answer or action == 'Kembali':
            clear_terminal(1.5, "Mengembalikan ke halaman login...")
            return
        elif action == 'Telusur, Cari, & Saring':
            search_filter()
        elif action == 'Ajukan Adopsi':
            adopsi(session)

def search_filter():
    while True:
        clear_terminal(0, None)
        print("""
HALAMAN TELUSUR, CARI, SARING 
1. Tampilkan semua hewan -> <kosong>,
2. Cari hewan berdasarkan nama -> <nama>,
3. Saring hewan berdasarkan spesies -> /f,
4. Kembali ke menu -> /r.
""")
        action = input(f"> ").lower()
        clear_terminal(0, None)
        filtered_list = {}
        if not action:
            filtered_list = animal_data
        elif action == "/r":
            break
        elif action == "/f":
            filtered_list = saring_hewan("species")
        else:
            for aniID, detail in animal_data.items():
                if action in detail['nama'].lower():
                    filtered_list[aniID] = detail
            
        if not filtered_list:
            print("Hewan tidak ditemukan!")
            input("Masukkan apa saja untuk kembali.\n> ")
            clear_terminal(0, None)
            continue
        else:
            show_table(filtered_list, ANIMAL_BARIS)

        pertanyaan = [
            inquirer.List(
                name = 'pilih_aksi',
                message = 'Cek detail hewan?',
                choices = ["Cek Detail", "Kembali"]
            )
        ]
        jawaban = inquirer.prompt(pertanyaan)
        aksi = jawaban['pilih_aksi']
        if not jawaban or aksi == "Kembali":
            return
        else:
            check_aniDetail(filtered_list)
            return filtered_list

def check_aniDetail(filtered_list):
    while True:
        questions = [
            inquirer.List(
                name = 'pilih_hewan',
                message = "Pilih hewan untuk dicek detailnya!",
                choices = [aniID for aniID in filtered_list.keys()] + ["Kembali"],
            )
        ]
        answers = inquirer.prompt(questions)
        aniID = answers['pilih_hewan']
        if not answers or aniID == "Kembali":
            return
        detail_dict = {aniID: animal_data[aniID]}
        tampilkan_detail_hewan(detail_dict, ANIMAL_DETAIL_BARIS)

def ajukan_adopsi(filtered_list, session):
    pertanyaan = [
        inquirer.List(
            name = "pilih_hewan",
            message = "Ajukan adopsi untuk hewan mana?",
            choices = [aniID for aniID in filtered_list.keys() if animal_data[aniID]['avail_adopt']] + ["Kembali"]
        )
    ]
    jawaban = inquirer.prompt(pertanyaan)
    pilihan_hewan = jawaban['pilih_hewan']
    if not jawaban or pilihan_hewan == "Kembali":
        return
    adopsi_req[pilihan_hewan] = {'pengaju': session, 'status': 'Pending'}
    animal_data[pilihan_hewan]['avail_adopt'] = False
    print(f"Permintaan adopsi {animal_data[pilihan_hewan]['nama']} diajukan!")
    input("Masukkan apa saja untuk kembali.\n> ")
    return

def adopsi(session):
    while True:
        clear_terminal(0, None)
        filtered_list = animal_data
        pertanyaan = [
            inquirer.List(
                name = "aksi",
                message = "Apa yang ingin anda lakukan?",
                choices = ["Langsung Buat Pengajuan", "Saring Hewan", "Kembali ke Navigasi"]
            )
        ]
        jawaban = inquirer.prompt(pertanyaan)
        aksi = jawaban['aksi']
        if not jawaban or aksi == "Kembali ke Navigasi":
            return
        
        elif aksi == "Langsung Buat Pengajuan":
            ajukan_adopsi(filtered_list, session)

        elif aksi == "Saring Hewan":
            pertanyaan = [
                inquirer.List(
                    name = "pilih_metodeSaring",
                    message = "Saring berdasarkan apa?",
                    choices = ["Age", "Species", "Sex", "Kembali"],
                )
            ]
            jawaban = inquirer.prompt(pertanyaan)
            kriteria = jawaban['pilih_metodeSaring']
            if not jawaban or kriteria == "Kembali":
                continue
            
            filtered_list = saring_hewan(kriteria)
            print(f"Menampilkan pilihan berdasarkan {kriteria}!")
            ajukan_adopsi(filtered_list, session)