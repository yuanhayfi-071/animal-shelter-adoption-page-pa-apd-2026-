from data import animal_data
from utils import show_animal, show_aniDetail

def show_menu():
    print("""
    Menu Navigasi
    1. Adopsi
    2. Serahkan hewan
""")

def adoption():
    show_animal()
    option = input("""
    Cek detail -> d + ID
    Kembali -> k
""").lower()
    
    if option == "k":
        return
    bagian = option.split()
    if len(bagian) > 0:
        if bagian[0] == "d" and bagian[1] in animal_data:
            show_aniDetail(bagian[1])
            return
    print("Perintah tidak ditemukan.")

def run_app():
    pass