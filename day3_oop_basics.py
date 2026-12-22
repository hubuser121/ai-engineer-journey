class Ticket:
    def __init__(self, title, priority):
        self.title = title
        self.priority = priority

    def show(self):
        print(self.title, "-", self.priority)

    def is_high(self):
        return self.priority == "High"


t1 = Ticket("VPN down", "High")
t2 = Ticket("Password reset", "Medium")
t1.show()
t2.show()
print(t1.is_high(), t2.is_high())

tickets = [t1, t2]
for t in tickets:
    if t.is_high():
        t.show()
