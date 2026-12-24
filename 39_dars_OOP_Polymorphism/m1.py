class EmailNotification:
    def send(self, message):
        print(f"Email orqali yuborildi: {message}")

class SMSNotification:
    def send(self, message):
        print(f"SMS orqali yuborildi: {message}")

class TelegramNotification:
    def send(self, message):
        print(f"Telegram orqali yuborildi: {message}")

message="Kurs ertaga boshlanadi"

notifications = [
	EmailNotification(),
	SMSNotification(),
	TelegramNotification()
]

for notification in notifications:
	notification.send(message)