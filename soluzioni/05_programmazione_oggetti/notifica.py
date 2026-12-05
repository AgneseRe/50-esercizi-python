# ESERCIZIO 43 - polimorfismo

class NotificaEmail:
    def __init__(self, destinatario: str):
        self.destinatario = destinatario

    def invia(self, messaggio: str) -> str:
        return f'Email a {self.destinatario}: "{messaggio}"'

class NotificaSMS:
    def __init__(self, numero_telefono: str):
        self.numero_telefono = numero_telefono

    def invia(self, messaggio: str) -> str:
        return f'SMS a {self.numero_telefono}: "{messaggio}"'

class NotificaPush:
    def __init__(self, device_id: str, app: str):
        self.device_id = device_id
        self.app = app

    def invia(self, messaggio: str) -> str:
        return f'Push su {self.app} {self.device_id}: "{messaggio}"'

notifiche = [
    NotificaEmail("guido@python.it"),
    NotificaSMS("+39 333 1234567"),
    NotificaPush("DEV-1234", "AppMeteo")
]

for n in notifiche:
    print(n.invia("Aggiornamento completato."))