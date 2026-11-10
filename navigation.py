from data import animal_data
from utils import input_validation, allAnimal_row, aniDetail_row, inquire, show_table, ANI_HEADER

def show_menu():
    print("""
Menu Navigasi
1. Search & Filter
2. Adopt Animal
""")

def search_filter():
    print("""
1. <name> look animal by name
2. Filter by species -> f
""")
    action = input_validation(msg="> ").lower()
    if action == "f":
        inquire()
    else:
        filtered_list = {}
        for aniID, detail in animal_data.items():
            if action in detail['name'].lower():
                filtered_list[aniID] = detail
        show_table(allAnimal_row(filtered_list), ANI_HEADER)

def adoption():
    option = input("""
1. Check detail -> d + ID
2. Return -> r
""").lower()
    
    if option == "r":
        return
    bagian = option.split()
    if len(bagian) > 0:
        if bagian[0] == "d" and bagian[1] in animal_data:
            aniDetail_row(bagian[1])
            return
    print("Command not found.")

def run_app():
    search_filter()