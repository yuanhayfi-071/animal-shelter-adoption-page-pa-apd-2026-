from auth import username
from data import animal_data, adoption_req
from utils import clear_terminal, allAnimal_row, aniDetail_row, show_table, ANI_HEADER
import inquirer

def menu():
    clear_terminal(0, None)
    while True:
        clear_terminal()
        print("""
NAVIGATION MENU
1. Browse, Search, & Filter
2. Adopt Animal
3. Return
""")
        question = [
            inquirer.List(
                name = 'navigate_to',
                message = 'Which do you want to do?',
                choices = ['1','2','3'],
                default = '1'
            )
        ]
        answer = inquirer.prompt(question)
        action = answer['navigate_to']
        if action == '1':
            search_filter()
        elif action == '2':
            adoption()
        elif action == '3':
            return
        else:
            print("Invalid input!")

def search_filter():
    while True:
        clear_terminal(0, None)
        print("""
BROWSE, SEARCH, & FILTER PAGE
<blank> show all animal,
<name> look for animal by name,
/f filter by species,
/r return to menu.""")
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
ADOPTION PAGE
<animal ID> put the cute little things in your adoption list <3,
/r return to menu.
""").lower()
    
    if option == "/r":
        return
    else:
        if option in list(animal_data.keys()):
            adoption_req[username] = [animal_data[option]]
            print(f"Your adoption for {animal_data[option]['name']} has been submitted!")
            input("Enter anything to return.\n> ")
            return   
    print("Command not found.")

def run_app():
   menu()