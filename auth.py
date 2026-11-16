from data import users
import inquirer
from utils import clear_terminal, input_validation
def login_menu():
    while True:
        print("""
Selamat datang di animal shelter adoption!
Sudah punya akun -> 1. Login
Belum punya akun -> 2. Sign up
Tutup aplikasi -> 3. Exit
""")

        question = [
            inquirer.List(
                name= 'pick_regist',
                message= 'option',
                choices= ['1','2','3'],
                default= '1'
            ) 
        ]

        answer = inquirer.prompt(question)
        action = answer['pick_regist']

        if action == "1":
            session = login()
            return session
        elif action == "2":
            sign_up()
        elif action == "3":
            exit()

def login():
    while True:
        username = input('Masukkan username atau "/k"\n> ').strip().lower()
        if username == "/k":
            clear_terminal(msg= 'mengembalikan ke halaman regis...')
            return
        for user in users:
            if username == user:
                password = input('masukan password> ')
                if password == users[user]['password']:
                    print('berhasil login!')
                    clear_terminal()
                    return username
                else:
                    print('password salah!')
                    continue
        print('username tidak ditemukan!')

def sign_up():
    while True:
        new_username = input_validation(msg='Masukkan username baru atau "/k" untuk kembali\n>')
        if new_username == "/k":
            clear_terminal(msg= 'mengembalikan ke halaman regis...')
            return
        for user in users:
            if new_username == user:
                print('username sudah digunakan!')
                continue
        new_password = input('masukan password baru.\n> ')
        iduser = len(users) + 1
        users[new_username] = {'id':iduser, 'role':'user', 'password': new_password, 'dashboard':{}}
        break