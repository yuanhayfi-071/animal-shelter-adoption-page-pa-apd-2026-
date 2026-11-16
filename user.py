from data import animal_data, adoption_req
from utils import clear_terminal, allAnimal_row, aniDetail_row, show_table, ANI_HEADER, profile
import inquirer

def user_menu(session):
    clear_terminal(1.5, "Membersihkan terminal...")
    while True:
        clear_terminal(0, None)
        print("""
NAVIGATION MENU
1. My Profile
2. Browse, Search, & Filter
3. Adopt Animal
4. Return
""")
        question = [
            inquirer.List(
                name = 'navigate_to',
                message = 'Which do you want to do?',
                choices = ['My Profile','Browse, Search, & Filter','Adopt Animal', 'Return'],
                default = 'My Profile'
            )
        ]
        answer = inquirer.prompt(question)
        action = answer['navigate_to']
        if action == 'My Profile':
            profile(session)
        elif action == 'Browse, Search, & Filter':
            search_filter()
        elif action == 'Adopt Animal':
            adoption(session)
        elif action == 'Return':
            clear_terminal(1.5, "Mengembalikan ke halaman login...")
            return

def search_filter():
    while True:
        clear_terminal(0, None)
        print("""
BROWSE, SEARCH, & FILTER PAGE
1. Show all animal -> <blank>,
2. Search animal by name -> <name>,
3. Filter animal by species -> /f,
4. Return to menu -> /r.
""")
        action = input(f"\n> ").lower()
        clear_terminal(0, msg=None)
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

def adoption(session):
    option = input("""
ADOPTION PAGE
1. Request adoption -> <animal ID>,
2. Return to menu -> /r
""").lower()
    
    if option == "/r":
        return
    else:
        if option in animal_data:
            adoption_req[option] = {'requester': session, 'status': 'Pending'}
            animal_data[option]['avail_adopt'] = False
            print(f"Your adoption for {animal_data[option]['name']} has been submitted!")
            input("Enter anything to return.\n> ")
            return
    print("Command not found.")