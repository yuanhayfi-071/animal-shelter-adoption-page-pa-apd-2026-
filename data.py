animal_data = {
    "cat1":{
        "nama":"Matcha Latte",
        "species":"Kucing",
        "variety":"Mujaer",
        "age":"1 Bulan",
        "sex":"Betina",
        "avail_adopt": True,
        "notes":"Matcha Latte suka minum matcha."
    },
    "cat2":{
        "nama":"Nyan Kitty",
        "species":"Kucing",
        "variety":"Kucing Oren",
        "age":"3 Tahun",
        "sex":"Jantan",
        "avail_adopt": True,
        "notes":"Grasak-grusuk."
    },
    "redpanda1":{
        "nama":"Uratanuki",
        "species":"Red Panda",
        "variety":"Yokai",
        "age":"300 Tahun",
        "sex":"Jantan",
        "avail_adopt": True,
        "notes":"Yang ini ngejar, ya."
    },
    "kapibara1":{
        "nama":"Mas Bro",
        "species":"Kapibara",
        "variety":"Kecil",
        "age":"1 Minggu",
        "sex":"Jantan",
        "avail_adopt": True,
        "notes":"Pemalas dia."
    },
    "kelinci1":{
        "nama":"Abraham",
        "species":"Kelinci",
        "variety":"Jawa",
        "age":"1 Bulan",
        "sex":"Betina",
        "avail_adopt": True,
        "notes":"Kalau lari suka kesandung."
    },
    "anjing1":{
        "nama":"Reza Arab",
        "species":"Anjing",
        "variety":"Chihuahua",
        "age":"1 tahun",
        "sex":"Jantan",
        "avail_adopt": True,
        "notes":"Sedang depresi."
    },
    "hamster1":{
        "nama":"Hacimi",
        "species":"Hamster",
        "variety":"Chinese",
        "age":"1 Bulan",
        "sex":"Betina",
        "avail_adopt": True,
        "notes":"Gampang mati."
    },
    "burung1":{
            "nama":"Bento",
            "species":"Burung",
            "variety":"Kenari",
            "age":"7 Bulan",
            "sex":"Jantan",
            "avail_adopt": True,
            "notes":"Tiap pagi selalu berisik."
    },
    "ular1":{
            "nama":"Wakwaw",
            "species":"Ular",
            "variety":"Piton",
            "age":"90 Tahun",
            "sex":"Jantan",
            "avail_adopt": True,
            "notes":"Pendekar."
    },
    "kodok1":{
            "nama":"Zuma",
            "species":"Kodok",
            "variety":"Pacman",
            "age":"100 Tahun",
            "sex":"Betina",
            "avail_adopt": True,
            "notes":"Berputar-putar."
    },
    "kura-kura1":{
            "nama":"Sensei",
            "species":"Kura-Kura",
            "variety":"Brazil",
            "age":"10 Tahun",
            "sex":"Jantan",
            "avail_adopt": True,
            "notes":"Sesepuh."
    },
    "ikan1":{
            "nama":"Iwak Tempe",
            "species":"Ikan",
            "variety":"Cupang",
            "age":"2 Bulan",
            "sex":"Betina",
            "avail_adopt": True,
            "notes":"Bisa bernafas."
    },
    "marmut1":{
            "nama":"Hamut",
            "species":"Marmut",
            "variety":"American",
            "age":"3 Bulan",
            "sex":"Jantan",
            "avail_adopt": True,
            "notes":"Gakbisa anteng."
    },
    "tupai1":{
            "nama":"Hacimi",
            "species":"Tupai",
            "variety":"Bajing",
            "age":"8 Bulan",
            "sex":"Betina",
            "avail_adopt": True,
            "notes":"Terjun bebas."
    },
    "otter1":{
            "nama":"Totok",
            "species":"Otter",
            "variety":"Danau Toba",
            "age":"1 Bulan",
            "sex":"Jantan",
            "avail_adopt": True,
            "notes":"Suka keluyuran."
    },
    "iguana1":{
            "nama":"Asep",
            "species":"Iguana",
            "variety":"Badak",
            "age":"2 Tahun",
            "sex":"Jantan",
            "avail_adopt": True,
            "notes":"Sangar."
    },
    "laba-laba1":{
            "nama":"Mang Alek",
            "species":"Laba-Laba",
            "variety":"Sunda",
            "age":"1 Tahun",
            "sex":"Jantan",
            "avail_adopt": True,
            "notes":"Pemalas."
    },
    "rubah1":{
            "nama":"Ruben Onsu",
            "species":"Rubah",
            "variety":"Red Fox",
            "age":"4 Bulan",
            "sex":"Jantan",
            "avail_adopt": True,
            "notes":"Moodnya beRUBAH-ubah."
    },
    "axolotl1":{
            "nama":"Unyu",
            "species":"Axolotl",
            "variety":"Goa",
            "age":"3 Bulan",
            "sex":"Betina",
            "avail_adopt": True,
            "notes":"Merenung."
    },
    "chincilla1":{
            "nama":"Cikuro",
            "species":"Chincilla",
            "variety":"Blasteran",
            "age":"5 Bulan",
            "sex":"Betina",
            "avail_adopt": True,
            "notes":"Bulunya halus."
    },
    "musang1":{
            "nama":"Masokis",
            "species":"Musang",
            "variety":"Pinggir Hutan",
            "age":"4 Tahun",
            "sex":"Jantan",
            "avail_adopt": True,
            "notes":"Dalam masa pemulihan."
    }
}

adopsi_req = {}

JENIS_HEWAN = [
    "Kucing", "Anjing", "Kelinci", "Hamster", "Marmut",
    "Burung", "Kenari", "Ikan Koi", "Ikan Cupang", "Kura-kura",
    "Iguana", "Ular", "Tikus", "Landak Mini", "Sugar Glider",
    "Chincilla", "Kapibara", "Kodok", "Kura-Kura", "Ikan",
    "Tupai", "Otter", "Laba-Laba", "Rubah", "Axolotl", "Musang"
]

users = {
    'tiki':{
        'id': 1, 
        'role': 'admin', 
        'password': '111'
    },
    'toko':{
        'id': 2, 
        'role': 'user', 
        'password': '222'
    },
    'alhaitham':{
        'id': 3,
        'role': 'user',
        'password': 'lightoffoliarincision'
    },
    'kaveh':{
        'id': 4,
        'role': 'user',
        'password': 'kaveh123'
    },
    'dravigndr':{
        'id': 5,
        'role': 'user',
        'password': 'dawnwinery'
    },
    'vedrfolnir':{
        'id': 6,
        'role': 'user',
        'password': 'thevisionary',
    },
    'ildottore':{
        'id': 7,
        'role':'user',
        'password': 'zandikthedoctor',
    },
    'yingxing':{
        'id': 8,
        'role': 'user',
        'password': 'furnancemaster',
    },
    'anaxagoras':{
        'id': 9,
        'role': 'user',
        'password': 'SkeMma720',
    },
    'phaeton':{
        'id': 10,
        'role': 'user',
        'password': 'wisebelle2026',
    },
    'tartaglia':{
        'id': 11,
        'role': 'user',
        'password': 'ajax@monoceroscaeli'
    }
}