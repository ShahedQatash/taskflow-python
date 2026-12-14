class Notifier:
    def send(self, to, message):
          raise NotImplementedError

class EmailNotifier(Notifier):
    def send(self, to, message):
      print(f"Email to {to}:{message}")

class SMSNotifier(Notifier):
    def send(self, to, message):
        print(f"SMS to {to}:{message}")

for n in [EmailNotifier(), SMSNotifier()]:
    n.send("sara","task' deploy' is due today")




class WhatsAppNotifier(Notifier):
    def send(self, to, message):
         print(f"WhatsaApp to {to} :{message}")

def notify_user(notifier, name):
    notifier.send(name, "You have a new tas")

for n in [WhatsAppNotifier(), EmailNotifier() , SMSNotifier()]:
    notify_user(n,"sara")