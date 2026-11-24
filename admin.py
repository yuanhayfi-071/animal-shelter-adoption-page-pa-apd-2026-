from utils import show_table, clear_terminal, input_validation, USER_BARIS, ADOPT_REQ_BARIS
from data import users, adopsi_req, animal_data
import inquirer

JENIS_HEWAN = [
    "Kucing", "Anjing", "Kelinci", "Hamster", "Marmut",
    "Burung Beo", "Kenari", "Ikan Koi", "Ikan Cupang", "Kura-kura",
    "Iguana", "Ular", "Tikus", "Landak Mini", "Sugar Glider",
]

ANIMAL_HEADER = ["ID", "Nama", "Spesies", "Varietas", "Umur", "Kelamin", "Tersedia", "Catatan"]

def konfirmasi(pesan):
    """Tampilkan konfirmasi Ya/Tidak. Return True jika user memilih Ya."""
    jawaban = inquirer.prompt([
        inquirer.Confirm("ok", message=pesan, default=False)
    ])
    return bool(jawaban and jawaban["ok"])

def format_umur(umur):
    """Umur bisa berupa list [3, 'tahun'] atau string."""
    if isinstance(umur, (list, tuple)):
        return " ".join(str(x) for x in umur)
    return str(umur)

def parse_umur(teks):
    """Ubah '3 tahun' menjadi [3, 'tahun']. Return None jika format salah."""
    bagian = teks.split()
    if len(bagian) < 2 or not bagian[0].isdigit():
        return None
    bagian[0] = int(bagian[0])
    return bagian

def baris_hewan(data):
    """Ubah dict hewan menjadi baris tabel."""
    return [
        [
            id_hewan,
            h["name"],
            h["species"],
            h["variety"],
            format_umur(h["age"]),
            h["sex"],
            "Ya" if h["avail_adopt"] else "Tidak",
            h["notes"],
        ]
        for id_hewan, h in data.items()
    ]

def pilih_hewan(pesan):
    """Pilih hewan dari daftar. Return id hewan atau None."""
    if not animal_data:
        print("Belum ada data hewan.")
        return None
    pilihan = [
        (f"{id_hewan} - {h['name']} ({h['species']})", id_hewan)
        for id_hewan, h in animal_data.items()
    ]
    pilihan.append(("Kembali", None))
    jawaban = inquirer.prompt([
        inquirer.List("hewan", message=pesan, choices=pilihan)
    ])
    return jawaban["hewan"] if jawaban else None

def buat_id_hewan(spesies):
    """
    Format id: spesies(n+1), n = jumlah hewan spesies tsb saat ini.
    Contoh: kucing3. Jika bentrok (misal setelah ada yang dihapus),
    nomor dinaikkan sampai id benar-benar unik.
    """
    prefix = spesies.lower().replace(" ", "")
    n = sum(
        1 for h in animal_data.values()
        if h["species"].lower() == spesies.lower()
    )
    nomor = n + 1
    while f"{prefix}{nomor}" in animal_data:
        nomor += 1
    return f"{prefix}{nomor}"

def data_user():
    show_table(users, USER_BARIS, berhalaman=False)

# def detail_user():
#     show_table()
#     username = input("input username to see the detail user.\n> ").lower()
#     if username in users:
#         show_table(detail_user_row(username), DETAILUSER_HEADER)
#     else:
#         print(f'user {username} tidak ditemukan')
    
def delete_user():
    if not users:
        print("Belum ada user.")
        return
    username_list = list(users)
    answer = inquirer.prompt([
        inquirer.List(
            name="choosen user",
            message="pilih user yang ingin dihapus atau kembali",
            choices=username_list + ['kembali']
    )
    ]
    answer = inquirer.prompt(question)
    choosen_user = answer['choosen user'].lower()
    if choosen_user in users:
        if not konfirmasi(f"Yakin ingin menghapus user '{choosen_user}'?"):
            print("Penghapusan user dibatalkan.")
            return
        del users[choosen_user]
        print(f"user {choosen_user} berhasil dihapus")

def cari_filter_hewan():
    """Menu search & filter hewan."""
    while True:
        jawaban = inquirer.prompt([
            inquirer.List(
                "mode",
                message="Cari / filter hewan",
                choices=[
                    "Cari berdasarkan nama",
                    "Filter berdasarkan jenis",
                    "Filter berdasarkan ketersediaan adopsi",
                    "Kembali",
                ],
            )
        ])
        if not jawaban or jawaban["mode"] == "Kembali":
            return

        mode = jawaban["mode"]
        if mode == "Cari berdasarkan nama":
            kata = input_validation(req_type="str", msg="Masukkan kata kunci nama.\n> ").lower()
            hasil = {i: h for i, h in animal_data.items() if kata in h["name"].lower()}
        elif mode == "Filter berdasarkan jenis":
            j = inquirer.prompt([
                inquirer.List("jenis", message="Pilih jenis hewan", choices=JENIS_HEWAN)
            ])
            if not j:
                continue
            hasil = {
                i: h for i, h in animal_data.items()
                if h["species"].lower() == j["jenis"].lower()
            }
        else:
            j = inquirer.prompt([
                inquirer.List("status", message="Tampilkan hewan yang", choices=["Tersedia", "Tidak tersedia"])
            ])
            if not j:
                continue
            tersedia = j["status"] == "Tersedia"
            hasil = {i: h for i, h in animal_data.items() if h["avail_adopt"] == tersedia}

        if hasil:
            show_table(baris_hewan(hasil), ANIMAL_HEADER)
        else:
            print("Tidak ada hewan yang cocok.")

def lihat_daftar_hewan():
    """Tampilkan semua hewan, lalu bisa lanjut ke search & filter."""
    if animal_data:
        show_table(baris_hewan(animal_data), ANIMAL_HEADER)
    else:
        print("Belum ada data hewan.")

    jawaban = inquirer.prompt([
        inquirer.List(
            "lanjut",
            message="Pilih aksi",
            choices=["Cari & filter hewan", "Kembali"],
        )
    ])
    if jawaban and jawaban["lanjut"] == "Cari & filter hewan":
        cari_filter_hewan()

def tambah_hewan():
    j = inquirer.prompt([
        inquirer.List("jenis", message="Pilih jenis hewan", choices=JENIS_HEWAN + ["Batal"])
    ])
    if not j or j["jenis"] == "Batal":
        return
    spesies = j["jenis"]

    id_baru = buat_id_hewan(spesies)
    print(f"ID hewan otomatis: {id_baru}")

    nama = input_validation(req_type="str", msg="Tolong masukkan nama hewan yang baru. \n> ")
    varietas = input_validation(req_type="str", msg="Tolong masukkan nama varietas yang baru. \n> ")
    while True:
        umur_teks = input_validation(req_type="str", msg="Tolong masukkan umur hewan baru (3 tahun, 10 bulan, dll). \n> ")
        umur = parse_umur(umur_teks)
        if umur:
            break
        print("Format salah! Kata pertama harus berupa angka, lalu satuan (contoh: 3 tahun).")
    kelamin = input_validation(req_type="str", msg="Tolong masukkan jenis kelamin hewan baru. \n> ")
    catatan = input_validation(req_type="str", msg="Tolong masukkan catatan baru. \n> ")

    print(f"\nID: {id_baru} | Nama: {nama} | Spesies: {spesies} | Varietas: {varietas} "
          f"| Umur: {format_umur(umur)} | Kelamin: {kelamin} | Catatan: {catatan}")
    if not konfirmasi("Simpan data hewan ini?"):
        print("Penambahan hewan dibatalkan.")
        return

    animal_data[id_baru] = {
        'nama': nama,
        "species": spesies,
        "variety": varietas,
        "age": umur,
        "sex": kelamin,
        "avail_adopt": True,
        "notes": catatan,
    }
    print(f"Hewan {nama} dengan id {id_baru} berhasil ditambahkan!")

def hapus_hewan():
    id_hewan = pilih_hewan("Pilih hewan yang ingin dihapus")
    if id_hewan is None:
        return
    nama = animal_data[id_hewan]["name"]
    if not konfirmasi(f"Yakin ingin menghapus {nama} ({id_hewan})?"):
        print("Penghapusan hewan dibatalkan.")
        return
    del animal_data[id_hewan]
    adoption_req.pop(id_hewan, None)
    print(f"{id_hewan} berhasil dihapus!")

def edit_hewan():
    id_hewan = pilih_hewan("Pilih hewan yang ingin diedit")
    if id_hewan is None:
        return

    atribut_list = ["name", "species", "variety", "age", "sex", "avail_adopt", "notes"]
    jawaban = inquirer.prompt([
        inquirer.List("atribut", message="Pilih atribut yang ingin diedit", choices=atribut_list)
    ])
    if not jawaban:
        return
    atribut = jawaban["atribut"]

    if atribut == "species":
        j = inquirer.prompt([
            inquirer.List("v", message="Pilih jenis baru", choices=JENIS_HEWAN)
        ])
        if not j:
            return
        nilai_baru = j["v"]
    elif atribut == "avail_adopt":
        j = inquirer.prompt([
            inquirer.List("v", message="Tersedia untuk adopsi?", choices=["Ya", "Tidak"])
        ])
        if not j:
            return
        nilai_baru = j["v"] == "Ya"
    elif atribut == "age":
        while True:
            teks = input_validation(req_type="str", msg="Masukkan umur baru (contoh: 3 tahun). \n> ")
            nilai_baru = parse_umur(teks)
            if nilai_baru:
                break
            print("Format salah! Kata pertama harus berupa angka.")
    else:
        nilai_baru = input_validation(req_type="str", msg="Masukkan nilai atribut baru. \n> ")

    lama = animal_data[id_hewan][atribut]
    lama_str = format_umur(lama) if atribut == "age" else lama
    baru_str = format_umur(nilai_baru) if atribut == "age" else nilai_baru
    if not konfirmasi(f"Ubah {atribut} dari '{lama_str}' menjadi '{baru_str}'?"):
        print("Perubahan dibatalkan.")
        return

    animal_data[id_hewan][atribut] = nilai_baru
    print(f"atribut {atribut} berhasil diedit!")

def kelola_user():
    while True:
        clear_terminal()
        print(f"\nMENU KELOLA USER")
        show_table(users, USER_BARIS, berhalaman=False)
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
        show_table(adopsi_req, ADOPT_REQ_BARIS, berhalaman=False)
        if not adopsi_req:
            print("Belum ada pengajuan adopsi!")
            input("Masukkan apa saja untuk kembali.\n> ")
            return
        
        print(f"\nMENU KELOLA ADOPSI")
        if adopsi_req:
            adoptRequest_list = list(set([animal for animal in adopsi_req]))
            questions = [
                inquirer.List(
                    name = 'choose_request',
                    message = 'Pilih pengajuan atau kembali',
                    choices = adoptRequest_list + ['Kembali']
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

        menu[jawaban["pilihan"]]() #panggil menu yg dipilih
        clear_terminal(1.5, "Mengembalikan ke navigasi...")