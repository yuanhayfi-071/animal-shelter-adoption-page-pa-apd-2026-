from data import users, data_users

def login_menu():
    while True:
        print("""
        Selamat datang di animal shelter adoption!
        Sudah punya akun -> 1. Login
        Belum punya akun -> 2. Sign up
    """)
        opsi = input("> ")
        if opsi == "1":
            login()
        elif opsi == "2":
            sign_up()
        else:
            print("\nOpsi tidak ditemukan!")

def login():
    while True:
        username = input('Masukkan username> ')
        for user in users:
            if username == user['username']:
                password = input('masukan password> ')
                if password == user['password']:
                    print('berhasil login!')
                    break
                else:
                    print('password salah!')
                    return login_menu()
            else:
                print('username tidak ditemukan!')
                return login_menu()


def sign_up():
    new_username = input('masukan username baru> ')
    for user in users:
        if new_username == user['username']:
            print('username sudah digunakan!')
            return login_menu()
    new_password = input('masukan password baru> ')
    users.append({'role': 'user', 'username': new_username, 'password': new_password, })

login_menu()