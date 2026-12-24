class GoogleLogin:
    def login(self, username):
        print(f"Google orqali {username} tizimga kirdi")

class TelegramLogin:
    def login(self, username):
        print(f"Telegram orqali {username} tizimga kirdi")

class EmailLogin:
    def login(self, username):
        print(f"Email orqali {username} tizimga kirdi")


logins = [
	GoogleLogin(),
	TelegramLogin(),
	EmailLogin()
]

for login_system in logins:
	login_system.login("Ali")