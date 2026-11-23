from data import users
from auth import login_menu
from user import navigasi_user
from admin import navigasi_admin
from utils import clear_terminal

def run_app():
    while True:
        session = login_menu()
        if not session:
            continue
        clear_terminal(1.5, "Memproses navigasi...")
        if users[session]['role'] == "admin":
            navigasi_admin()
        else:
            navigasi_user(session)
            
if __name__ == "__main__":
    run_app()