from data import animal_data
from utils import clear_terminal, input_validation, allAnimal_row, aniDetail_row, show_table, ANI_HEADER
import inquirer

def menu():
    clear_terminal(0, None)
    while True:
        clear_terminal()
        print("""
Menu Navigasi
1. Browse, Search, & Filter
2. Adopt Animal
3. Return
""")
        action = input("> ")
        if action == "1":
            search_filter()
        elif action == "2":
            adoption()
        elif action == "3":
            break
        else:
            print("Action not found!")

def search_filter():
    while True:
        clear_terminal()
        print("""
BROWSE, SEARCH, & FILTER
<blank> to show all animal,
<name> look for animal by name,
/f filter by species,
/r to return.""")
        action = input(f"\n> ").lower()
        if not action:
            show_table(allAnimal_row(animal_data), ANI_HEADER)
            continue

        if action == "/r":
            break

        filtered_list = {}
        if action == "/f":
            speciesList = list(set([animal['species'] for animal in animal_data.values()]))
            question = [
                inquirer.List(
                    name="filterBy",
                    message="Choose a species to look for.",
                    choices=speciesList,
                    default=speciesList[0]
                )
            ]
            answer = inquirer.prompt(question)
            chosenSpecies = answer['filterBy'].lower()
            for aniID, detail in animal_data.items():
                if chosenSpecies in detail['species'].lower():
                    filtered_list[aniID] = detail
       
        else:
            for aniID, detail in animal_data.items():
                if action in detail['name'].lower():
                    filtered_list[aniID] = detail
        
        if not filtered_list:
            print("Animal not found!")
            continue
        else:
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
    menu()