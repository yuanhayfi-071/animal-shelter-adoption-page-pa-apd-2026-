from utils import show_table, userdata_row, DATAUSER_HEADER, detail_user_row, DETAILUSER_HEADER, show_table, adoptionRequest_row, ADOPTREQ_HEADER, input_validation
from data import users, adoption_req, animal_data
import inquirer

def data_user():
    show_table(userdata_row(), DATAUSER_HEADER)

def detail_user():
    username = input("input username to see the detail user.\n> ").lower()
    show_table(detail_user_row(username), DETAILUSER_HEADER)

def delete_user():
    username_list = list(set([user for user in users]))
    question = [
        inquirer.List(
            name="choosen user",
            message="choose user to delete",
            choices=username_list,
            default=username_list[0]
    )
    ]
    answer = inquirer.prompt(question)
    choosen_user = answer['choosen user'].lower()
    if choosen_user in users:
        del users[choosen_user]
        print(f"user {choosen_user} berhasil dihapus")

def tambah_hewan():
    idbaru = input_validation(req_type="str", msg = "Tolong masukkan id hewan yang baru. \n>")
    namahewanbaru = input_validation(req_type="str", msg = "Tolong masukkan nama hewan yang baru.\n> ")
    namaspeciesbaru = input_validation(req_type="str", msg = "Tolong masukkan nama species yang baru.\n> ") 
    namavarietasbaru = input_validation(req_type="str", msg = "Tolong masukkan nama varietas yang baru.\n> ")
    umurbaru = input_validation(req_type="str", msg = "Tolong masukkan umur baru yang baru(3 tahun, 10 bulan, dll).\n> ") 
    namajeniskelaminbaru = input_validation(req_type="str", msg = "Tolong masukkan nama jenis kelamin hewan baru.\n> ")
    catatanbaru = input_validation(req_type="str", msg = "Tolong masukkan catatan baru. \n> ")

    umurbaru = umurbaru.split()
    if umurbaru[0].isdigit:
        umurbaru[0] = int(umurbaru[0])
    else: 
        print("kata pertama harus berupa angka!")
        return
     
    animal_data[idbaru] = {
        "name": namahewanbaru,
        "species": namaspeciesbaru,
        "variety": namavarietasbaru,
        "age": umurbaru,
        "sex": namajeniskelaminbaru,
        "avail_adopt": True,
        "notes": catatanbaru,
    }
    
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

tambah_hewan()