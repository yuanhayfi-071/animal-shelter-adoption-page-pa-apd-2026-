from tabulate import tabulate
import os
import time
import inquirer
from data import animal_data

def yesno(flag):
    return '✅' if flag else '❌'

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

def buat_table(data, baris):
    judul = [judul for judul, x in baris]
    kolom = []
    for key, value in data.items():
        isi_kolom = []
        for x, f_lambda in baris:
            isi_kolom.append(f_lambda(key, value))
        kolom.append(isi_kolom)
    return kolom, judul

def show_table(data, baris, slots=10, berhalaman=True):
    kolom, judul = buat_table(data, baris) #tabelnya baru dibuat di dalam fungsi
    if not kolom:
        print("Data masih kosong!")
        return None

    if not berhalaman:
        print(tabulate(kolom, judul, tablefmt="grid"))
        return

    total_pages = (len(kolom) + slots - 1) // slots #hitung pages dg. pembulatan ke atas
    page_num = 0
    while True:
        start = page_num * slots #penomoran item per-halaman
        end = start + slots
        kolom_inPage = kolom[start:end]

        print(f"\nPage {page_num + 1}/{total_pages}")
        print(tabulate(kolom_inPage, judul, tablefmt="grid"))

        aksi = ["Sebelumnya", "Lanjut", "Tutup"]
        pertanyaan = [
            inquirer.List(
                name = 'pilih_aksi',
                message = 'Pilih aksi untuk melanjutkan.',
                choices = aksi
            )
        ]
        jawaban = inquirer.prompt(pertanyaan)
        aksi = jawaban['pilih_aksi']

        if not jawaban or aksi == "Tutup":
            return
        elif aksi == "Sebelumnya" and page_num > 0:
            page_num -= 1
        elif aksi == "Lanjut" and page_num < total_pages - 1:
            page_num += 1

def tampilkan_detail_hewan(data, baris, slots=10, berhalaman=True):
    kolom, judul = buat_table(data, baris) 
    if not kolom:
        print("Data masih kosong!")
        return None

    if not berhalaman:
        print(tabulate(kolom, judul, tablefmt="grid"))
        return
    
    total_pages = (len(kolom) + slots - 1) // slots 
    page_num = 0
    while True:
        start = page_num * slots 
        end = start + slots
        kolom_inPage = kolom[start:end]

        print(f"\nPage {page_num + 1}/{total_pages}")
        print(tabulate(kolom_inPage, judul, tablefmt="grid"))
        input("Masukkan apa saja untuk kembali.\n> ")
        clear_terminal(0, None)
        return
        
def saring_hewan(kriteria):
    kriteria = kriteria.lower()
    filtered_dict = {}
    isi_kriteria = list(set([animal[kriteria] for animal in animal_data.values()]))
    pertanyaan = [
        inquirer.List(
            name = "filterBy",
            message = f"Pilih {kriteria} untuk disaring",
            choices = isi_kriteria
        )
    ]
    jawaban = inquirer.prompt(pertanyaan)
    kriteria_terpilih = jawaban['filterBy'].lower()
    if not jawaban:
        return

    for aniID, detail in animal_data.items():
        if kriteria_terpilih in detail[kriteria].lower():
           filtered_dict[aniID] = detail
    return filtered_dict