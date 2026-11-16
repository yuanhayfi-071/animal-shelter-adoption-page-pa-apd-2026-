from data import adoption_req, animal_data
from utils import show_table, adoptionRequest_row, ADOPTREQ_HEADER
import inquirer

def check_adoptRequest():
    show_table(adoptionRequest_row(), ADOPTREQ_HEADER)

def manage_adoptRequest():
    check_adoptRequest()
    if adoption_req:
        adoptRequest_list = list(set([animal for animal in adoption_req]))
        questions = [
            inquirer.List(
                name = 'choose_request',
                message = 'Pilih pengajuan atau kembali',
                choices = adoptRequest_list + ['Kembali'],
                default = adoptRequest_list[0]
            ),
            inquirer.List(
                name = 'accept?',
                message  ='Setujui pengajuan?',
                choices = ['Ya', 'Tidak'],
                default = 'Ya'
            )
        ]
        answers = inquirer.prompt(questions)
        chosen_request = answers['choose_request']
        accepted = answers['accept?']
        if chosen_request == 'Kembali':
            return
        if accepted == True:
            teradopsi = animal_data.pop(chosen_request)
            print(f"Pengajuan adopsi {teradopsi['name']} disetujui!")
        else:
            print(f"Pengajuan adopsi {animal_data[chosen_request]['name']} ditolak!")
            animal_data[chosen_request]['avail_adopt'] = True
        del(adoption_req[chosen_request])