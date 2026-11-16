animal_data = {
    "cat1":{
        "name":"Matcha Latte",
        "species":"Kucing",
        "variety":"Mujaer",
        "age":[1, "Month"],
        "sex":"Female",
        "avail_adopt": True,
        "notes":"Matcha Latte suka minum matcha."
    },
    "cat2":{
        "name":"Nyan Kitty",
        "species":"Kucing",
        "variety":"Kucing Oren",
        "age":[3, "Years"],
        "sex":"Male",
        "avail_adopt": True,
        "notes":"Grasak-grusuk."
    },
    "redpanda1":{
        "name":"Uratanuki",
        "species":"Red Panda",
        "variety":"Yokai",
        "age":[300, "Years"],
        "sex":"Male",
        "avail_adopt": True,
        "notes":"Yang ini ngejar, ya."
    }
}

adoption_req = {}
new_user = []
new_data_users = []

users = {
    'tiki':{
        'id': 1, 
        'role': 'admin', 
        'password': '111', 
        'dashboard': {
        'nama': 'ho lee shit',
        'email': 'holeeshit@gmail.com',
        'jumlah diadopsi': 5
    }
    },
    'toko':{
        'id': 2, 
        'role': 'user', 
        'password': '222',
        'dashboard': {
        'nama': 'sigit rendang',
        'email': 'sigitrendang@gmail.com',
        'jumlah_diadopsi': 1
    }
    }
}