class Ticket:
    def __init__(self, title):
        self.title = title

t1 = Ticket("VPN")
print(t1.title)  # VPN

def priority(text):
    if "urgent" in text.lower():
        return "High"
    if "password" in text.lower():
        return "Medium"
    return "Low"

print(priority("Urgent VPN down"))  # High
