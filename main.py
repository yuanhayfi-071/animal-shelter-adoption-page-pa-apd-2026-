from data import users
from auth import login_menu
from user import user_menu
from admin import check_adoptRequest, manage_adoptRequest, tambah_hewan

def run_app():
    while True:
        session = login_menu()
        if not session:
            continue
        if users[session]['role'] == "admin":
            tambah_hewan()
        else:
            user_menu(session)

if __name__ == "__main__":
    run_app()