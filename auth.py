from data import users
import inquirer
import sys
from utils import clear_terminal, input_validation
def login_menu():
    clear_terminal()
    while True:
        clear_terminal()
        print("""
Selamat datang di animal shelter adoption center!
1. Sudah punya akun? -> Login
2. Belum punya akun -> Sign Up
3. Tutup aplikasi -> Exit
""")
        question = [
            inquirer.List(
                name= 'pick_regist',
                message= 'option',
                choices= ['Login','Sign Up','Exit'],
                default= 'Login'
            ) 
        ]
        answer = inquirer.prompt(question)
        if not answer:
            print("Menutup aplikasi...")
            sys.exit()
        action = answer['pick_regist']
        
        if action == "Login":
            session = login()
            return session
        elif action == "Sign Up":
            sign_up()
        elif action == "Exit":
            exit()

def login():
    while True:
        username = input('Masukkan username atau "/k"\n> ').strip().lower()
        if username == "/k":
            clear_terminal(msg= 'Mengembalikan ke halaman regis...')
            return
        if username not in users:
            print('Username tidak ditemukan!\n')
            continue
            
        password = input('\nMasukkan password> ')
        if password == users[username]['password']:
            print(f'Berhasil login!\nSelamat datang, {username}!')
            return username
        print('Password salah!')
        
def sign_up():
    while True:
        new_username = input_validation(msg='Masukkan username baru atau "/k" untuk kembali.\n> ')
        if new_username == "/k":
            clear_terminal(msg= 'Mengembalikan ke halaman regis...')
            return
        if new_username in users:
            print('Username sudah digunakan!')
            continue
        new_password = input('Masukkan password baru.\n> ')
        
        iduser = len(users) + 1
        users[new_username] = {'id':iduser, 'role':'user', 'password': new_password}
        print(f"Akun {new_username} berhasil dibuat!")
        clear_terminal(1.5, "Mengembalikan ke halaman login...")
        break