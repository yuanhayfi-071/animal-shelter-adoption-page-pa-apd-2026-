from utils import yesno

ANIMAL_BARIS = [
    ("ID Hewan", lambda key, value: key), #lambda adalah fungsi di dalam data
    ("Nama", lambda key, value: value['nama']), #tugas lambda key, value di sini adalah
    ("Spesies", lambda key, value: value['species']), #memecah dictionary menjadi key, value
    ("Tersedia?", lambda key, value: yesno(value['avail_adopt'])), #lalu mengembalikan apapun setelah ":"
]

ANIMAL_DETAIL_BARIS = ANIMAL_BARIS[:3] + [
    ("Variety",     lambda key, value: value['variety']),
    ("Age",         lambda key, value: f"{value['age'][0]} {value['age'][1]}"),
    ("Sex",         lambda key, value: value['sex']),
    ("Available?",  lambda key, value: yesno(value['avail_adopt'])),
    ("Notes",       lambda key, value: value['notes']),
]

ADOPT_REQ_BARIS = [
    ("ID Hewan", lambda key, value: key),
    ("Pengaju", lambda key, value: value['pengaju']),
    ("Status", lambda key, value: value['status'])
]

USER_BARIS = [
    ("Username",    lambda key, value: key),
    ("ID",          lambda key, value: value['id']),
    ("Role",        lambda key, value: value['role']),
]

JENIS_HEWAN = [
    "Kucing", "Anjing", "Kelinci", "Hamster", "Marmut",
    "Burung Beo", "Kenari", "Ikan Koi", "Ikan Cupang", "Kura-kura",
    "Iguana", "Ular", "Tikus", "Landak Mini", "Sugar Glider",
]

ANIMAL_HEADER = ["ID", "Nama", "Spesies", "Varietas", "Umur", "Kelamin", "Tersedia", "Catatan"]
