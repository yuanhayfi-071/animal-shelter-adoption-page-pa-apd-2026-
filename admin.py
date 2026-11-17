from utils import show_table, userdata_row, DATAUSER_HEADER, detail_user_row, DETAILUSER_HEADER
from data import users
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